# Priority Classification — Threshold Analysis

## Objective

Evaluate whether class-specific decision threshold adjustments improve the balanced Logistic Regression priority classifier.

## Baseline test results

- Accuracy: 0.4478
- Macro-F1: 0.4096
- Weighted-F1: 0.4330

## Selected class-specific thresholds

| Priority | Threshold |
|---|---:|
| High | 0.20 |
| Low | 0.20 |
| Medium | 0.15 |
| Urgent | 0.30 |

Thresholds were selected using validation data only.

## Tuned test results

- Accuracy: 0.4732
- Macro-F1: 0.4242
- Weighted-F1: 0.4566

## Per-class F1 comparison

| Priority | Baseline F1 | Tuned F1 |
|---|---:|---:|
| High | 0.2538 | 0.4000 |
| Low | 0.6294 | 0.6300 |
| Medium | 0.4577 | 0.4700 |
| Urgent | 0.2974 | 0.2000 |

## Interpretation

Threshold adjustment improved overall test Macro-F1 from 0.4096 to 0.4242 and accuracy from 44.78% to 47.32%.

High and Medium classification improved, while Urgent classification deteriorated. The tuned model therefore provides a better aggregate Macro-F1 but does not necessarily provide safer priority escalation.

## Limitation

The selected thresholds optimize validation Macro-F1. They do not optimize the operational cost of missing urgent tickets. A production system would require a separately defined escalation policy, validation of probability calibration, and cost-sensitive evaluation.

## Conclusion

Threshold tuning produced a modest improvement in overall classification performance. However, the reduction in Urgent recall must be addressed before considering the model suitable for operational ticket prioritization.