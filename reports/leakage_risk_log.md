# Week 2 — Data Leakage and Model Risk Log

**Project:** Enterprise AI IT Support Ticket Intelligence  
**Dataset:** 1.5 million IT support tickets  
**Evaluation:** Chronological, target-specific train/validation/test splits

## 1. Risk register

| ID | Risk | Evidence | Mitigation / Action | Status |
|---|---|---|---|---|
| R01 | Exact duplicate leakage | 277,373 unique description groups identified | Exact-description clusters were separated across train, validation and test | Controlled for exact duplicates |
| R02 | Near-duplicate leakage | MinHash pilot identified candidate pairs in a 10,000-text sample | Full near-duplicate validation and cluster-aware separation remain necessary | Partially investigated |
| R03 | Category target leakage | Category models achieved 1.00 test Macro-F1 across four ML models | Removed selected generic phrases and product context; performance remained perfect. Investigate source generation and label construction | Not conclusively ruled out |
| R04 | Priority label inconsistency | 129,096 exact-description groups had conflicting priority labels | Conflicting groups excluded from priority-specific splits | Mitigated for this experiment |
| R05 | Assigned-team label inconsistency | 74,809 exact-description groups had conflicting assigned-team labels | Conflicting groups excluded from assigned-team-specific splits | Mitigated for this experiment |
| R06 | Temporal distribution shift | Chronological train/validation/test split used | Compare performance across time periods and monitor future data | Requires monitoring |
| R07 | Synthetic or template artifacts | Ticket descriptions contain structured and repeated wording patterns | Validate on independently collected real-world tickets | Open |
| R08 | Missing business context | Priority errors include tickets where impact or urgency is not explicit | Consider structured features such as affected users, business impact and SLA | Known limitation |
| R09 | Imbalanced classification | Priority class-level performance varies substantially | Compared class weights and threshold adjustments; report Macro-F1 and per-class metrics | Investigated |
| R10 | Threshold optimization overfitting | Thresholds selected using validation Macro-F1 | Preserve the test set for final evaluation; further external validation is required | Controlled for this experiment |

## 2. Split strategy

The project used representative records from exact-description clusters and chronological ordering.

Target-specific splits were created to exclude groups with conflicting labels for the relevant prediction target.

The resulting datasets were:

| Target | Train | Validation | Test | Conflicting groups excluded |
|---|---:|---:|---:|---:|
| Category | 194,161 | 41,606 | 41,606 | 0 |
| Priority | 103,794 | 22,241 | 22,242 | 129,096 |
| Assigned team | 141,795 | 30,384 | 30,385 | 74,809 |

These counts represent unique-description representatives, not all 1.5 million original ticket rows.

## 3. Category classification risk

All four trained category models achieved perfect test Macro-F1.

The result remained unchanged after removing selected generic support phrases and product context from ticket descriptions.

This suggests that issue-specific vocabulary strongly predicts category labels in the available dataset.

However, perfect performance may also reflect synthetic data construction, highly predictable templates or other dataset-specific patterns.

No claim of production-level generalization should be made without independent external validation.

## 4. Priority classification risk

The balanced Logistic Regression model achieved:

- Baseline test Macro-F1: 0.4096
- Tuned test Macro-F1: 0.4242
- Tuned test accuracy: 0.4732

Threshold adjustment improved aggregate Macro-F1, but Urgent-class F1 declined from approximately 0.2974 to 0.2000.

This trade-off is important. The model should not automatically determine operational escalation decisions without a validated escalation policy and human review.

## 5. Limitations

1. Exact duplicate isolation does not guarantee complete near-duplicate isolation.
2. Conflicting labels were excluded for priority and assigned-team experiments, which reduces the available training data.
3. The category results require independent validation.
4. TF-IDF models do not fully capture business impact or operational context.
5. No production deployment or real-world operational validation has been established by these experiments.

## 6. Overall assessment

The project implemented text preprocessing, exact duplicate-aware chronological splitting, TF-IDF baselines, class imbalance comparisons, threshold experiments and error analysis.

The main remaining concerns are near-duplicate validation, category performance verification, label consistency and external validation.

**Conclusion:** The current models are experimental baselines and should not yet be treated as production-ready ticket classification systems.

## Week 2 documentation update

Notebook/report population date: 2026-12-17

The accompanying notebooks document baseline modelling, imbalance evaluation and error analysis. Existing sampled test results are historical exploratory results. Full-training confirmation must be documented separately.
