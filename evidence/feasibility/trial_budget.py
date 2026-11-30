"""Scenario arithmetic only; not measured duration, power, or human-study results."""
import json
rows = []
for conditions in (4, 6):  # PI brief: 2 cues x 2 mismatch; alternative: 3 cues x 2 mismatch
    for repeats in (4, 6, 8):
        for seconds_per_trial in (30, 45):
            trials = conditions * repeats
            fixed_minutes = 10 + 3 + 6 + 5  # briefing + familiarization + breaks + questionnaire
            rows.append({'conditions': conditions, 'repeats': repeats, 'main_trials': trials,
                         'assumed_trial_seconds': seconds_per_trial,
                         'assumed_fixed_minutes': fixed_minutes,
                         'estimated_total_minutes': trials * seconds_per_trial / 60 + fixed_minutes})
assert len(rows) == 12
assert [r for r in rows if r['conditions']==4 and r['repeats']==6 and r['assumed_trial_seconds']==30][0]['estimated_total_minutes'] == 36
print(json.dumps({'status': 'scenario_calculation_only', 'rows': rows}, indent=2))
