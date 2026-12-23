# Recommendation and pilot

## Why 72 hours

| Alert when still open after | Incidents alerted | Alerts that end late | Late incidents caught |
|---|---|---|---|
| 24 h | 35.9% | 59.0% | 99.8% |
| 48 h | 29.5% | 71.8% | 99.7% |
| **72 h** | **25.6%** | **82.6%** | **99.7%** |
| 96 h | 22.8% | 91.5% | 98.5% |

Test on incidents opened in May 2016, moderate and low priority, with a known resolution time. 24 h creates too many alerts. 96 h leaves little time to act. 72 h keeps the same catch as 48 h with fewer alerts.

The rule works because long incidents are late incidents. It does not explain why they are long; it only gives someone the chance to ask in time.

## Six-week pilot

| Weeks | Action | Condition to continue |
|---|---|---|
| 1 | Correct the report: count incidents, show both figures | The head of the desk accepts the definition |
| 2 | Review the target for critical incidents | A target that has been met at least once |
| 3-6 | Alert at 72 h for one team, with a named owner | Misses fall compared with a similar team without the alert |

**Stop rule:** if alerts are opened but nothing is done within a day, stop. The problem is then workload, not information.

## Do not

- Do not rank people. The data shows incidents, not their difficulty.
- Do not close incidents in bulk to improve the figure.
