#!/usr/bin/env python3
import json
from pathlib import Path


def summarize_dir(path: Path):
    rows = []
    for f in sorted(path.glob('*.json')):
        d = json.loads(f.read_text())
        rows.append({
            'file': f.name,
            'success': d.get('success'),
            'exit_reason': d.get('exit_reason'),
            'time_taken': round(float(d.get('time_taken', 0.0)), 2),
            'total_cost': round(float(d.get('total_cost', 0.0)), 4),
            'planner_rounds': max([m.get('index', 0) for m in d.get('planner', [])] + [0]),
            'num_executors': len(d.get('executors', [])),
            'autoprompter_enabled': d.get('autoprompter_enabled', False),
        })
    return rows


def print_rows(title, rows):
    print(f'\n== {title} ==')
    if not rows:
        print('No logs found.')
        return
    for r in rows:
        print(f"{r['file']}: success={r['success']} exit={r['exit_reason']} "
              f"cost=${r['total_cost']} time={r['time_taken']}s "
              f"planner_rounds={r['planner_rounds']} executors={r['num_executors']}")


def agg(rows):
    if not rows:
        return {}
    n = len(rows)
    succ = sum(1 for r in rows if r['success'])
    avg_cost = sum(r['total_cost'] for r in rows) / n
    avg_time = sum(r['time_taken'] for r in rows) / n
    return {'runs': n, 'successes': succ, 'success_rate': succ / n, 'avg_cost': avg_cost, 'avg_time': avg_time}


if __name__ == '__main__':
    base = Path('.').resolve()
    no_auto = summarize_dir(base / 'logs_minimal_no_auto')
    with_auto = summarize_dir(base / 'logs_minimal_with_auto')

    print_rows('Without Auto-Prompter', no_auto)
    print_rows('With Auto-Prompter', with_auto)

    print('\n== Aggregate ==')
    print('Without Auto:', agg(no_auto))
    print('With Auto   :', agg(with_auto))
