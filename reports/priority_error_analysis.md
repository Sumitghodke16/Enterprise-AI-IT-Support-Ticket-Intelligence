# Priority Classification — Error Analysis

## 1. Objective

Analyze incorrect predictions made by the tuned balanced Logistic Regression priority classifier using the held-out test dataset.

## 2. Overall results

- Test tickets: 22,242
- Correct predictions: 10,526
- Incorrect predictions: 11,716
- Error rate: 52.68%
- Test accuracy: 47.32%
- Test Macro-F1: 0.4242

## 3. Most frequent error patterns

| Actual priority | Predicted priority | Errors |
|---|---|---:|
| Medium | Low | 2,228 |
| High | Medium | 1,876 |
| Low | Medium | 1,507 |
| Urgent | High | 1,132 |
| Medium | High | 1,129 |
| High | Urgent | 1,012 |
| High | Low | 922 |
| Urgent | Medium | 801 |

## 4. Observations from ticket examples

The inspected examples included:

- API documentation requests labeled Medium but predicted Low.
- IP access restriction requests labeled High but predicted Medium.
- Performance problems affecting an entire team labeled Low but predicted Medium.
- Potential data exposure labeled Urgent but predicted High.
- SSO configuration requests labeled High but predicted Medium.

These examples indicate that issue descriptions do not always explicitly communicate the business impact or urgency associated with the assigned priority.

## 5. Main error patterns

### Medium versus Low

The model frequently confuses routine support requests with Medium-priority tickets.

### High versus Medium

Some requests involving access restrictions, billing changes, and SSO configuration are under-classified.

### Urgent versus High

Potentially serious security or service-related issues can be predicted as High instead of Urgent.

## 6. Possible contributing factors

1. Priority is not always explicitly expressed in ticket descriptions.
2. Business impact and number of affected users may be missing.
3. SLA requirements and deadlines are not necessarily represented in the text.
4. Similar descriptions can receive different priority labels.
5. TF-IDF represents word importance but does not fully capture business context.

These are potential explanations, not proven causes.

## 7. Data-quality limitation

The earlier exact-duplicate audit identified 129,096 description groups with conflicting priority labels. These groups were excluded from the priority-specific classification splits.

This indicates a possible priority-label consistency issue that should be investigated with domain experts.

## 8. Recommendations

- Include business impact and affected-user count as structured features when available.
- Include SLA and escalation information where operationally appropriate.
- Review conflicting priority labels with domain experts.
- Evaluate urgent-ticket recall separately from aggregate Macro-F1.
- Avoid automatic priority decisions without human review for potentially critical incidents.

## 9. Conclusion

The tuned priority classifier achieved a test Macro-F1 of 0.4242. Threshold adjustment improved overall performance compared with the baseline, but Urgent classification remained weak.

The results demonstrate that ticket priority prediction requires more than issue-description text. Business impact, SLA context, and consistent priority labels are important for reliable operational use.