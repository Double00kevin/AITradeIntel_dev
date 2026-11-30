"""Bounded H6-11 pilot; existing market-only gateway, in-memory bars, aggregate output."""
import argparse
from collections import Counter
from datetime import date, datetime, time, timedelta, timezone
import hashlib
import json
from pathlib import Path
import subprocess
from statistics import NormalDist
from zoneinfo import ZoneInfo

import numpy as np

CT = ZoneInfo('America/Chicago')
START, END, REFERENCE = date(2026, 10, 19), date(2026, 11, 27), date(2026, 10, 16)
HOLDOUT = date(2026, 11, 16)
CONTRACT = '/NQZ26'
ADAPTER = Path('C:/Users/doubl/Projects/SchwabGateway/src/mcp.mjs')


def stamp(day, clock):
    return datetime.combine(day, time.fromisoformat(clock), CT)


def gateway(tool, arguments):
    if tool not in {'gateway_health', 'market_history', 'market_hours'}:
        raise ValueError('Tool outside this study scope')
    if not ADAPTER.is_file():
        raise RuntimeError('Existing gateway adapter not found')
    request = {'jsonrpc': '2.0', 'id': 1, 'method': 'tools/call',
               'params': {'name': tool, 'arguments': arguments}}
    process = subprocess.run(['node.exe', str(ADAPTER)], input=json.dumps(request) + '\n',
                             capture_output=True, text=True, timeout=35, check=False)
    if process.returncode:
        raise RuntimeError('Gateway adapter failed; stderr not exposed')
    response = json.loads(process.stdout)['result']
    if response.get('isError'):
        raise RuntimeError('Gateway refused ' + tool + '; check its supported health diagnostic')
    raw = response['content'][0]['text']
    return json.loads(raw), hashlib.sha256(raw.encode('utf-8')).hexdigest()


def session_hours(body, day):
    entry = body['data']['equity']['EQ']
    if entry['date'] != day.isoformat():
        raise ValueError('Calendar response date mismatch')
    if not entry['isOpen']:
        return None
    hours = entry['sessionHours']['regularMarket']
    if len(hours) != 1:
        raise ValueError('Ambiguous regular session')
    opening, closing = (datetime.fromisoformat(hours[0][key]) for key in ('start', 'end'))
    if opening.utcoffset() is None or closing.utcoffset() is None:
        raise ValueError('Calendar timezone missing')
    opening, closing = opening.astimezone(CT), closing.astimezone(CT)
    if opening.date() != day or closing.date() != day or closing <= opening:
        raise ValueError('Invalid session boundaries')
    return opening, closing


def index_bars(body):
    data = body['data']
    if data.get('symbol') != CONTRACT or data.get('empty'):
        raise ValueError('Dated NQ contract absent or mismatched')
    indexed = {}
    for bar in data['candles']:
        ms = bar['datetime']
        prices = [float(bar[key]) for key in ('open', 'high', 'low', 'close')]
        if not isinstance(ms, int) or ms % 60000 or not np.all(np.isfinite(prices)) or min(prices) <= 0:
            raise ValueError('Invalid minute timestamp or price')
        op, hi, lo, cl = prices
        if not lo <= min(op, cl) <= max(op, cl) <= hi:
            raise ValueError('Inconsistent OHLC')
        moment = datetime.fromtimestamp(ms / 1000, timezone.utc)
        if moment in indexed:
            raise ValueError('Duplicate timestamp; no silent deduplication')
        indexed[moment] = cl
    if not indexed:
        raise ValueError('No candles')
    return indexed


def fixed_calendar():
    """Only this registered window; primary NYSE 2026 calendar checked 2026-11-30."""
    calendar, day = {}, REFERENCE
    while day <= END:
        if day.weekday() < 5:
            calendar[day] = None if day == date(2026, 11, 26) else (
                stamp(day, '08:30'), stamp(day, '12:00' if day == date(2026, 11, 27) else '15:00'))
        day += timedelta(days=1)
    return calendar


def build_sample(bars, calendar):
    rows, excluded, prior = [], [], None
    for day, hours in sorted(calendar.items()):
        if hours is None:
            if START <= day <= END:
                excluded.append({'date': str(day), 'reason': 'cash_market_closed'})
            continue
        if START <= day <= END:
            opening, closing = hours
            reason = None
            if opening != stamp(day, '08:30') or closing != stamp(day, '15:00'):
                reason = 'early_or_nonstandard_cash_session'
            elif prior is None:
                reason = 'previous_scheduled_session_unavailable'
            else:
                expected = [opening + timedelta(minutes=i) for i in range(390)]
                previous_bar = prior[1] - timedelta(minutes=1)
                if any(moment not in bars for moment in expected):
                    reason = 'missing_cash_aligned_minute'
                elif previous_bar not in bars:
                    reason = 'missing_immediately_previous_cash_close'
                else:
                    x = np.log(bars[stamp(day, '08:59')] / bars[previous_bar])
                    y = np.log(bars[stamp(day, '14:59')] / bars[stamp(day, '14:29')])
                    rows.append((day, float(x), float(y)))
            if reason:
                excluded.append({'date': str(day), 'reason': reason})
        # Even an incomplete day's calendar stays the next day's reference.
        # Never substitute the last day that happened to have observations.
        prior = hours
    return rows, excluded


def fit_model(rows):
    if len(rows) < 20:
        raise ValueError('Fewer than 20 usable sessions; empirical model withheld')
    x, y = np.array([(r[1], r[2]) for r in rows]).T
    design = np.column_stack([np.ones(len(x)), x])
    if np.linalg.matrix_rank(design) != 2:
        raise ValueError('Predictor is constant')
    inverse = np.linalg.inv(design.T @ design)
    coefficients = inverse @ design.T @ y
    residual = y - design @ coefficients
    scores = design * residual[:, None]
    meat = scores.T @ scores
    for lag in range(1, 6):
        cross = scores[lag:].T @ scores[:-lag]
        meat += (1 - lag / 6) * (cross + cross.T)
    covariance = inverse @ meat @ inverse * len(rows) / (len(rows) - 2)
    se = float(np.sqrt(max(0, covariance[1, 1])))
    critical = NormalDist().inv_cdf(0.975)
    total = float(np.sum((y - y.mean()) ** 2))
    result = {'n': len(rows), 'alpha': float(coefficients[0]), 'beta': float(coefficients[1]),
              'beta_hac5_se': se,
              'beta_approx_95pct_ci': [float(coefficients[1] - critical * se),
                                     float(coefficients[1] + critical * se)],
              'r_squared': float(1 - residual @ residual / total) if total > 0 else None}
    train, test = [r for r in rows if r[0] < HOLDOUT], [r for r in rows if r[0] >= HOLDOUT]
    result['holdout'] = {'train_n': len(train), 'test_n': len(test), 'available': False}
    if len(train) >= 15 and len(test) >= 5:
        tx, ty = np.array([(r[1], r[2]) for r in train]).T
        vx, vy = np.array([(r[1], r[2]) for r in test]).T
        training_design = np.column_stack([np.ones(len(tx)), tx])
        if np.linalg.matrix_rank(training_design) != 2:
            return result
        trained = np.linalg.lstsq(training_design, ty, rcond=None)[0]
        prediction = np.column_stack([np.ones(len(vx)), vx]) @ trained
        regression_mse = float(np.mean((vy - prediction) ** 2))
        baseline_mse = float(np.mean((vy - ty.mean()) ** 2))
        result['holdout'].update(available=True, regression_mse=regression_mse,
                                 training_mean_baseline_mse=baseline_mse,
                                 relative_mse_reduction=(1 - regression_mse / baseline_mse)
                                 if baseline_mse > 0 else None)
    return result


def run():
    health, _ = gateway('gateway_health', {})
    if health.get('error') or health.get('auth') != 'ok' or health.get('status') == 'blocked':
        raise RuntimeError('Existing gateway is not ready; do not bypass its guard')
    calendar = fixed_calendar()
    checked_day = date(2026, 11, 27)
    body, calendar_hash = gateway('market_hours', {'markets': ['equity'], 'date': str(checked_day)})
    if session_hours(body, checked_day) != calendar[checked_day]:
        raise ValueError('Schwab and official cash-calendar boundaries disagree')
    receipts = [{'source': 'https://www.nyse.com/trade/hours-calendars',
                 'verified_on': '2026-11-30', 'scope': '2026-10-16 through 2026-11-27'},
                {'date': str(checked_day), 'sha256': calendar_hash, 'received_at': body['receivedAt']}]
    history, digest = gateway('market_history', {
        'symbol': CONTRACT, 'frequencyType': 'minute', 'frequency': 1,
        'startDate': int(stamp(REFERENCE, '00:00').timestamp() * 1000),
        'endDate': int(stamp(END + timedelta(days=1), '00:00').timestamp() * 1000)})
    bars = index_bars(history)
    rows, exclusions = build_sample(bars, calendar)
    metrics = fit_model(rows)
    return {'status': 'COMPLETED_BOUNDED_PILOT', 'study': 'I-005 / H6-11 NQ adaptation',
            'contract': CONTRACT, 'target_start': str(START), 'target_end': str(END),
            'history_received_at': history['receivedAt'], 'history_response_sha256': digest,
            'bar_count': len(bars), 'earliest_bar_utc': min(bars).isoformat(),
            'latest_bar_utc': max(bars).isoformat(),
            'usable_dates': [str(r[0]) for r in rows], 'exclusions': exclusions,
            'exclusion_counts': dict(Counter(e['reason'] for e in exclusions)),
            'metrics': metrics, 'calendar_receipts': receipts,
            'limits': ['Six-week single-contract pilot; no 2019+ generalization.',
                       'HAC interval and small holdout are approximate and underpowered.',
                       'Gateway bar-start convention not independently tick-verified.',
                       'No raw-bar archive, trading simulation, causal or profitability claim.']}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, help='Save aggregate-only JSON; never raw bars.')
    args = parser.parse_args()
    result = run()
    rendered = json.dumps(result, indent=2, allow_nan=False) + '\n'
    if args.output:
        if args.output.exists():
            raise SystemExit('Refusing to overwrite an existing result')
        args.output.write_text(rendered, encoding='utf-8')
    print(json.dumps({k: v for k, v in result.items() if k != 'calendar_receipts'}, indent=2))
