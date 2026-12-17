# Week 2 ? Full-Training Baseline Confirmation

## 1. Objective

Confirm selected TF-IDF + Logistic Regression baselines using the
complete target-specific training blocks. Model selection metrics
were calculated on validation data only.

## 2. Overall validation results

| Target | Class weight | Training rows | Validation rows | Accuracy | Macro-F1 | Weighted-F1 |
|---|---|---:|---:|---:|---:|---:|
| category | nan | 194,161 | 41,606 | 1.0000 | 1.0000 | 1.0000 |
| priority | nan | 103,794 | 22,241 | 0.5103 | 0.4055 | 0.4779 |
| priority | balanced | 103,794 | 22,241 | 0.4561 | 0.4101 | 0.4356 |
| assigned_team | nan | 141,795 | 30,384 | 0.7996 | 0.7288 | 0.7341 |
| assigned_team | balanced | 141,795 | 30,384 | 0.8147 | 0.7982 | 0.7991 |

## 3. Per-class validation metrics

### Category ? ordinary

| Class | Precision | Recall | F1-score | Support |
|---|---:|---:|---:|---:|
| Account Management | 1.0000 | 1.0000 | 1.0000 | 4168 |
| Authentication & Access | 1.0000 | 1.0000 | 1.0000 | 3669 |
| Billing | 1.0000 | 1.0000 | 1.0000 | 3917 |
| Bugs & Errors | 1.0000 | 1.0000 | 1.0000 | 3710 |
| Data Sync | 1.0000 | 1.0000 | 1.0000 | 3797 |
| Integrations & API | 1.0000 | 1.0000 | 1.0000 | 3833 |
| Onboarding & How-To | 1.0000 | 1.0000 | 1.0000 | 3844 |
| Performance | 1.0000 | 1.0000 | 1.0000 | 3707 |
| Refunds | 1.0000 | 1.0000 | 1.0000 | 3553 |
| Security | 1.0000 | 1.0000 | 1.0000 | 3677 |
| Subscription | 1.0000 | 1.0000 | 1.0000 | 3731 |

### Priority ? ordinary

| Class | Precision | Recall | F1-score | Support |
|---|---:|---:|---:|---:|
| High | 0.4741 | 0.5331 | 0.5018 | 5868 |
| Low | 0.5837 | 0.7155 | 0.6429 | 6397 |
| Medium | 0.4670 | 0.4860 | 0.4763 | 7496 |
| Urgent | 1.0000 | 0.0004 | 0.0008 | 2480 |

### Priority ? balanced

| Class | Precision | Recall | F1-score | Support |
|---|---:|---:|---:|---:|
| High | 0.4659 | 0.1385 | 0.2136 | 5868 |
| Low | 0.5837 | 0.7155 | 0.6429 | 6397 |
| Medium | 0.4671 | 0.4809 | 0.4739 | 7496 |
| Urgent | 0.2329 | 0.4637 | 0.3101 | 2480 |

### Assigned Team ? ordinary

| Class | Precision | Recall | F1-score | Support |
|---|---:|---:|---:|---:|
| Billing | 0.9111 | 1.0000 | 0.9535 | 5230 |
| Engineering | 0.6686 | 1.0000 | 0.8014 | 6895 |
| Security | 0.8850 | 1.0000 | 0.9390 | 2477 |
| Tier 1 Support | 0.8424 | 0.9191 | 0.8791 | 10325 |
| Tier 2 Support | 0.7669 | 0.0374 | 0.0713 | 5457 |

### Assigned Team ? balanced

| Class | Precision | Recall | F1-score | Support |
|---|---:|---:|---:|---:|
| Billing | 0.9111 | 1.0000 | 0.9535 | 5230 |
| Engineering | 0.6852 | 0.9231 | 0.7866 | 6895 |
| Security | 0.8850 | 1.0000 | 0.9390 | 2477 |
| Tier 1 Support | 0.9388 | 0.8657 | 0.9007 | 10325 |
| Tier 2 Support | 0.5750 | 0.3198 | 0.4110 | 5457 |

## 4. Interpretation

- Category achieved perfect validation scores. This requires further
  investigation of synthetic templates, label clues and leakage risks.
- Priority class weighting improved Macro-F1 slightly while reducing
  accuracy. Rare-class performance must be assessed using per-class
  precision and recall.
- Assigned-team class weighting improved both validation accuracy
  and Macro-F1 in this experiment.

## 5. Evaluation limitations

- These results use the full available training blocks.
- Validation data was used for evaluation and model comparison.
- The test set was not evaluated by this confirmation script.
- Earlier exploratory experiments repeatedly inspected the test set;
  therefore it cannot be described as an untouched benchmark.
- Full-training validation performance does not establish performance
  on future production tickets.

## 6. Artifacts

Saved under `artifacts/week2_full_train_confirmation/`:
- Five trained pipeline files.
- Five per-class validation metric files.
- Full-training validation comparison CSV.
