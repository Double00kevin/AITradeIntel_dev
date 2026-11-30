"""Synthetic calculation/input checks only; these are not market findings."""
from datetime import date, timedelta, timezone
import importlib.util
from pathlib import Path
import unittest

import numpy as np

spec = importlib.util.spec_from_file_location('i005', Path(__file__).with_name('Run-I005.py'))
study = importlib.util.module_from_spec(spec)
spec.loader.exec_module(study)


def full_day(day, value=110.0):
    start = study.stamp(day, '08:30')
    return {start + timedelta(minutes=i): value for i in range(390)}


class StudyChecks(unittest.TestCase):
    def test_overnight_included_and_final_half_hour(self):
        previous, day = date(2026, 10, 16), date(2026, 10, 19)
        bars = full_day(day)
        bars[study.stamp(day, '08:30')] = 150.0
        bars[study.stamp(day, '14:59')] = 121.0
        bars[study.stamp(previous, '14:59')] = 100.0
        calendar = {d: (study.stamp(d, '08:30'), study.stamp(d, '15:00')) for d in (previous, day)}
        rows, excluded = study.build_sample(bars, calendar)
        self.assertEqual(excluded, [])
        self.assertAlmostEqual(rows[0][1], np.log(1.1))
        self.assertAlmostEqual(rows[0][2], np.log(1.1))

    def test_dst_boundary_uses_local_cash_clock(self):
        before, after = date(2026, 10, 30), date(2026, 11, 2)
        self.assertEqual(study.stamp(before, '08:59').astimezone(timezone.utc).hour, 13)
        self.assertEqual(study.stamp(after, '08:59').astimezone(timezone.utc).hour, 14)
        self.assertEqual(len(full_day(after)), 390)

    def test_missing_minute_is_excluded_without_fill(self):
        day, previous = date(2026, 10, 19), date(2026, 10, 16)
        bars = full_day(day)
        del bars[study.stamp(day, '10:01')]
        bars[study.stamp(previous, '14:59')] = 100.0
        calendar = {d: (study.stamp(d, '08:30'), study.stamp(d, '15:00')) for d in (previous, day)}
        rows, excluded = study.build_sample(bars, calendar)
        self.assertFalse(rows)
        self.assertEqual(excluded[0]['reason'], 'missing_cash_aligned_minute')

    def test_missing_prior_session_does_not_skip_back(self):
        first, missing, day = date(2026, 10, 16), date(2026, 10, 19), date(2026, 10, 20)
        bars = full_day(day)
        bars[study.stamp(first, '14:59')] = 100.0
        calendar = {d: (study.stamp(d, '08:30'), study.stamp(d, '15:00')) for d in (first, missing, day)}
        rows, excluded = study.build_sample(bars, calendar)
        self.assertFalse(rows)
        self.assertEqual(excluded[-1]['reason'], 'missing_immediately_previous_cash_close')

    def test_holiday_and_early_close_reference(self):
        early, day = date(2026, 10, 19), date(2026, 10, 20)
        # Deliberately synthetic early-close calendar; no claim Oct 19 was one.
        bars = full_day(day)
        bars[study.stamp(early, '11:59')] = 100.0
        calendar = {early: (study.stamp(early, '08:30'), study.stamp(early, '12:00')),
                    day: (study.stamp(day, '08:30'), study.stamp(day, '15:00'))}
        rows, excluded = study.build_sample(bars, calendar)
        self.assertEqual(excluded[0]['reason'], 'early_or_nonstandard_cash_session')
        self.assertAlmostEqual(rows[0][1], np.log(1.1))
        calendar[day] = None
        self.assertEqual(study.build_sample(bars, calendar)[1][-1]['reason'], 'cash_market_closed')

    def test_dated_contract_duplicate_and_invalid_ohlc_rejected(self):
        bar = {'datetime': 1792413000000, 'open': 100, 'high': 101, 'low': 99, 'close': 100}
        body = {'data': {'symbol': study.CONTRACT, 'candles': [bar]}}
        self.assertEqual(len(study.index_bars(body)), 1)
        body['data']['symbol'] = '/NQH27'
        with self.assertRaises(ValueError): study.index_bars(body)
        body['data']['symbol'] = study.CONTRACT
        body['data']['candles'] = [bar, bar]
        with self.assertRaises(ValueError): study.index_bars(body)
        body['data']['candles'] = [dict(bar, high=90)]
        with self.assertRaises(ValueError): study.index_bars(body)

    def test_calendar_requires_matching_date_and_timezone(self):
        day = date(2026, 11, 27)
        entry = {'date': str(day), 'isOpen': True, 'sessionHours': {'regularMarket': [
            {'start': '2026-11-27T09:30:00-05:00', 'end': '2026-11-27T13:00:00-05:00'}]}}
        body = {'data': {'equity': {'EQ': entry}}}
        self.assertEqual(study.session_hours(body, day)[1].hour, 12)
        with self.assertRaises(ValueError): study.session_hours(body, date(2026, 11, 25))
        entry['sessionHours']['regularMarket'][0]['start'] = '2026-11-27T09:30:00'
        with self.assertRaises(ValueError): study.session_hours(body, day)

    def test_known_linear_relation_and_fixed_holdout(self):
        dates = [date(2026, 10, 19) + timedelta(days=i) for i in range(40)]
        rows = [(day, i / 10000, 0.0001 + 0.25 * i / 10000) for i, day in enumerate(dates)]
        result = study.fit_model(rows)
        self.assertAlmostEqual(result['beta'], 0.25)
        self.assertAlmostEqual(result['alpha'], 0.0001)
        self.assertAlmostEqual(result['r_squared'], 1.0)
        self.assertTrue(result['holdout']['available'])
        self.assertLess(result['holdout']['regression_mse'], 1e-25)
        self.assertEqual(result['holdout']['train_n'], 28)

    def test_unusable_small_or_constant_sample_withheld(self):
        rows = [(date(2026, 10, 19), 0.0, 0.001)] * 20
        with self.assertRaises(ValueError): study.fit_model(rows[:19])
        with self.assertRaises(ValueError): study.fit_model(rows)

    def test_holdout_does_not_retrain_on_test_outcomes(self):
        dates = [date(2026, 10, 19) + timedelta(days=i) for i in range(40)]
        rows = [(day, i / 10000, 0.0001 + 0.25 * i / 10000 +
                 (0.0002 if day >= study.HOLDOUT else 0)) for i, day in enumerate(dates)]
        self.assertAlmostEqual(study.fit_model(rows)['holdout']['regression_mse'], 0.0002 ** 2)

    def test_registered_calendar_and_cash_holiday(self):
        calendar = study.fixed_calendar()
        self.assertIsNone(calendar[date(2026, 11, 26)])
        self.assertEqual(calendar[date(2026, 11, 27)][1].hour, 12)
        self.assertNotIn(date(2026, 11, 28), calendar)

    def test_account_and_trade_tools_cannot_be_requested(self):
        for tool in ('account_positions', 'place_order', 'market_chain'):
            with self.assertRaises(ValueError): study.gateway(tool, {})


if __name__ == '__main__':
    unittest.main()
