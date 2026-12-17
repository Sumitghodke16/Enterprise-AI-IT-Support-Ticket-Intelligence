
@'
# Week 2 - Classification Error Analysis

## 1. Objective

This report analyses classification errors for three targets:
- Category
- Priority
- Assigned team

The purpose is to identify recurring confusion patterns, inspect representative ticket examples, discuss potential causes, and document limitations.

Error shares below refer to the percentage of all errors for the respective target, not the percentage of all test records.

---

## 2. Category Classification

### Result

The selected Logistic Regression model achieved:
- Test accuracy: 100%
- Macro-F1: 1.000
- Weighted-F1: 1.000
- Test records: 41,606

No misclassified examples were observed for this selected model.

### Interpretation

Perfect classification is unusual for a real-world text classification problem.

Possible explanations requiring investigation:
- Synthetic or template-generated ticket descriptions.
- Strong recurring wording patterns associated with category labels.
- Hidden label information in the text.
- Duplicate or near-duplicate patterns not fully isolated.
- Dataset construction rules that make categories unusually easy to infer.

### Limitation

The perfect result is not proof of production-level performance. The category result must be treated as suspicious until template, duplicate, near-duplicate and temporal leakage checks are completed.

---

## 3. Priority Classification

### Result

The threshold-tuned balanced Logistic Regression model produced:

- Test records: 22,242
- Correct predictions: 10,526
- Incorrect predictions: 11,716
- Accuracy: 47.32%
- Error rate: 52.68%
- Macro-F1: approximately 0.4242

These errors are from the threshold-tuned priority model. They must not be confused with the baseline balanced Logistic Regression confusion matrix.

### Major confusion patterns

| Actual -> Predicted | Errors | Share of errors |
|---|---:|---:|
| Medium -> Low | 2,228 | 19.02% |
| High -> Medium | 1,876 | 16.01% |
| Low -> Medium | 1,507 | 12.86% |
| Urgent -> High | 1,132 | 9.66% |
| Medium -> High | 1,129 | 9.64% |
| High -> Urgent | 1,012 | 8.64% |
| High -> Low | 922 | 7.87% |
| Urgent -> Medium | 801 | 6.84% |
| Medium -> Urgent | 552 | 4.71% |
| Urgent -> Low | 222 | 1.89% |
| Low -> High | 214 | 1.83% |
| Low -> Urgent | 121 | 1.03% |

### Representative examples

**High -> Medium**
- Billing currency change request.
- Request to change the number of seats.
- Request to restrict access to IP addresses.
- SSO configuration request.

**Medium -> Low**
- Request for API documentation.
- Company name change.
- Request for latest invoice.
- Manual re-synchronization request.

**Urgent -> High**
- Concern about possible data exposure.
- Changes not being saved.
- Disputed charge.

**Low -> Medium**
- Slow page loading affecting a team.
- API rate limits.
- Account closure request.

### Interpretation

The model struggles to distinguish priority levels using text alone.

Potential causes:
1. Ticket descriptions do not consistently communicate business impact.
2. Number of affected users is often missing.
3. Service criticality and SLA information are unavailable in the text.
4. Similar requests appear with different priority labels.
5. TF-IDF captures word patterns but does not fully understand operational context.

These are potential explanations, not confirmed causes.

### Threshold analysis

Threshold tuning improved aggregate Macro-F1 from approximately 0.4096 to 0.4242.

However, the Urgent-class F1 score declined to approximately 0.20.

Therefore, threshold tuning did not solve the priority classification problem and should not be treated as a safe automatic escalation policy.

---

## 4. Assigned-Team Classification

### Result

Model: Balanced Logistic Regression

- Test records: 30,385
- Correct predictions: 24,208
- Incorrect predictions: 6,177
- Accuracy: 79.67%
- Error rate: 20.33%
- Macro-F1: approximately 0.7874

### Major confusion patterns

| Actual -> Predicted | Errors | Share of errors |
|---|---:|---:|
| Tier 2 Support -> Engineering | 2,446 | 39.60% |
| Tier 1 Support -> Tier 2 Support | 853 | 13.81% |
| Tier 2 Support -> Tier 1 Support | 658 | 10.65% |
| Tier 1 Support -> Engineering | 653 | 10.57% |
| Engineering -> Tier 2 Support | 627 | 10.15% |
| Tier 2 Support -> Billing | 595 | 9.63% |
| Tier 2 Support -> Security | 345 | 5.59% |

### Representative examples

**Engineering -> Tier 2 Support**
- Timestamps showing the wrong timezone after synchronization.
- Performance degradation after an update.
- A misaligned and unclickable UI button.
- A previously working feature no longer working.

**Tier 1 Support -> Engineering**
- API rate limits.
- Changes not being saved.
- Slow data exports.
- Manual re-synchronization requests.

**Tier 1 Support -> Tier 2 Support**
- SSO configuration.
- Data-region changes.
- Unknown-device login alerts.

**Tier 2 Support -> Billing**
- Refund amount disputes.
- Denied refund appeals.
- Incorrect charges.

**Tier 2 Support -> Security**
- Possible data exposure.
- Suspected account compromise.
- Personal data deletion requests.

### Interpretation

The largest weakness is Tier 2 Support being classified as Engineering.

This accounts for 39.60% of assigned-team errors.

Potential causes:
1. Technical descriptions overlap between Engineering and Tier 2 Support.
2. The ticket text does not explain the organisation's escalation rules.
3. Tier 1 and Tier 2 responsibilities may not be distinguishable from the issue description alone.
4. Some routing decisions may depend on internal troubleshooting history or operational policy.

These explanations require further validation.

---

## 5. Cross-Target Findings

1. Category classification achieved perfect metrics, which requires additional leakage investigation.
2. Priority classification remains weak, especially for distinguishing High, Medium and Urgent.
3. Assigned-team classification performs better, but Tier 2 Support is frequently confused with Engineering.
4. Text-only features cannot reliably represent all business-impact and routing decisions.
5. More operational context may improve both priority and assigned-team classification.

---

## 6. Data Quality and Label-Noise Risks

Exact-description duplicate analysis identified:

- 156,587 exact duplicate groups.
- 129,096 groups with conflicting priority labels.
- 74,809 groups with conflicting assigned-team labels.
- 136,537 groups with at least one label conflict.

Conflicting-label groups were excluded from the respective target-specific split datasets.

This is evidence of label inconsistency in repeated descriptions. It is not a direct measurement of the maximum achievable model accuracy or a proven label-noise ceiling.

Near-duplicate analysis was only a 10,000-description pilot. It identified 213 candidate pairs, with 125 preliminary AI-assisted positive marks that were not human verified.

Therefore, complete near-duplicate isolation has not been demonstrated.

---

## 7. Leakage and Evaluation Limitations

| Risk | Current status |
|---|---|
| Exact duplicate leakage | Controlled in target-specific splits |
| Near-duplicate leakage | Partially investigated; unresolved |
| Category perfect score | Unresolved; requires investigation |
| Conflicting priority labels | Identified and excluded from target split |
| Conflicting assigned-team labels | Identified and excluded from target split |
| Temporal drift | Requires future monitoring |
| Synthetic/template patterns | Requires investigation |
| Missing business context | Known limitation |
| Threshold selection | Selected using validation data |

The test results have already been inspected during model comparison and error analysis. They should not be described as a completely untouched final benchmark.

---

## 8. Recommendations

1. Investigate category label patterns and possible template leakage.
2. Complete near-duplicate detection and cluster-aware separation.
3. Add business-impact and affected-user information for priority prediction.
4. Add escalation rules and troubleshooting history for team assignment.
5. Review conflicting labels with a domain expert.
6. Keep human review for urgent and security-related tickets.
7. Evaluate future tickets chronologically to assess temporal generalization.

---

## 9. Final Conclusion

The Week 2 experiments establish working TF-IDF classification baselines for category, priority and assigned-team prediction.

The results also reveal important limitations:
- Category performance is unusually perfect and needs investigation.
- Priority prediction is not reliable enough for autonomous operational decisions.
- Assigned-team prediction is promising as a baseline but has substantial Tier 2 and Engineering confusion.

These models should be treated as experimental baselines, not production-ready systems.

Further work should focus on data quality, leakage investigation, richer operational features and human-reviewed evaluation.
'@ | Set-Content -Path reports/error_analysis.md -Encoding UTF8

Write-Host "Created reports/error_analysis.md"
Get-Item reports/error_analysis.md | Select-Object Name, Length
