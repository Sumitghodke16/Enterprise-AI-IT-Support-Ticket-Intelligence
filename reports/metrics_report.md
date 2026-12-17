# Week 2 — Machine Learning Metrics and Evaluation Report

**Project:** Enterprise AI IT Support Ticket Intelligence  
**Dataset:** 1.5 million IT support tickets  
**Date:** 17 December 2026  
**Methods:** TF-IDF, Logistic Regression, Complement Naive Bayes, Linear SVM

---

## 1. Executive Summary

Week 2 focused on text preprocessing, duplicate-aware chronological splitting, baseline text classification, class imbalance evaluation, threshold adjustment and error analysis.

Three prediction targets were evaluated:

1. Category classification
2. Priority classification
3. Assigned-team classification

Fifteen baseline experiments were completed, including Dummy, Logistic Regression, balanced Logistic Regression, Complement Naive Bayes and Linear SVM for each target.

Category classification achieved perfect test performance, which requires independent validation because the dataset contains highly structured descriptions.

Priority classification was substantially more challenging. Threshold adjustment improved overall Macro-F1 from 0.4096 to 0.4242, but reduced Urgent-class F1.

---

## 2. Dataset and Split Summary

The original dataset contained 1.5 million ticket records.

Exact-description grouping identified 277,373 unique description groups.

Target-specific chronological splits:

| Target | Training | Validation | Test | Conflicting groups excluded |
|---|---:|---:|---:|---:|
| Category | 194,161 | 41,606 | 41,606 | 0 |
| Priority | 103,794 | 22,241 | 22,242 | 129,096 |
| Assigned team | 141,795 | 30,384 | 30,385 | 74,809 |

The splits were created using representative records from exact-description groups. Exact-description clusters were kept on one side of the split.

The baseline experiments used a training sample of 50,000 rows per target.

**Important:** These counts represent unique-description representatives, not all original ticket records. Conflicting-label groups were excluded for the affected target.

---

## 3. Text Representation

TF-IDF vectorization was used with:

- Unigrams and bigrams
- Minimum document frequency: 2
- Maximum document frequency: 95%
- Maximum features: 100,000
- Sublinear term frequency scaling

The vectorizer was fitted on training data and then applied to validation and test data.

Actual vocabulary sizes:

| Target | TF-IDF features |
|---|---:|
| Category | 2,515 |
| Priority | 1,826 |
| Assigned team | 2,139 |

---

## 4. Baseline Model Comparison

### 4.1 Category Classification

| Model | Validation Macro-F1 | Test Accuracy | Test Macro-F1 | Test Weighted-F1 |
|---|---:|---:|---:|---:|
| Dummy | 0.0166 | 0.1000 | 0.0165 | 0.0182 |
| Logistic Regression | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| Balanced Logistic Regression | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| Complement Naive Bayes | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| Linear SVM | 1.0000 | 1.0000 | 1.0000 | 1.0000 |

**Interpretation:** All four trained models achieved perfect test performance. A template-robustness experiment removed selected generic greetings, support phrases, closing phrases and product context. Test Macro-F1 remained 1.0000.

The result suggests that issue-specific vocabulary strongly predicts categories in this dataset. However, synthetic data-generation artifacts and other leakage risks have not been conclusively ruled out.

### 4.2 Priority Classification

| Model | Validation Macro-F1 | Test Accuracy | Test Macro-F1 | Test Weighted-F1 |
|---|---:|---:|---:|---:|
| Dummy | 0.1260 | 0.3343 | 0.1253 | 0.1675 |
| Logistic Regression | 0.4053 | 0.4964 | 0.3962 | 0.4628 |
| Balanced Logistic Regression | 0.4169 | 0.4478 | 0.4096 | 0.4330 |
| Complement Naive Bayes | 0.4053 | 0.4968 | 0.3963 | 0.4630 |
| Linear SVM | 0.4062 | 0.4949 | 0.3967 | 0.4622 |

**Interpretation:** Balanced Logistic Regression achieved the highest baseline validation and test Macro-F1. Class weighting improved Macro-F1 compared with ordinary Logistic Regression, although test accuracy decreased.

### 4.3 Assigned-Team Classification

| Model | Validation Macro-F1 | Test Accuracy | Test Macro-F1 | Test Weighted-F1 |
|---|---:|---:|---:|---:|
| Dummy | 0.1015 | 0.3290 | 0.0990 | 0.1629 |
| Logistic Regression | 0.7379 | 0.7866 | 0.7291 | 0.7221 |
| Balanced Logistic Regression | 0.7987 | 0.7967 | 0.7874 | 0.7799 |
| Complement Naive Bayes | 0.7822 | 0.8025 | 0.7709 | 0.7648 |
| Linear SVM | 0.7351 | 0.7869 | 0.7272 | 0.7204 |

**Interpretation:** Balanced Logistic Regression achieved the highest validation and test Macro-F1. Complement Naive Bayes achieved the highest test accuracy.

This demonstrates why accuracy and Macro-F1 should both be considered.

---

## 5. Priority Class-Level Evaluation

The balanced Logistic Regression baseline produced the following results:

| Priority | Precision | Recall | F1-score |
|---|---:|---:|---:|
| High | 0.4471 | 0.1772 | 0.2538 |
| Low | 0.5677 | 0.7062 | 0.6294 |
| Medium | 0.4592 | 0.4562 | 0.4577 |
| Urgent | 0.2319 | 0.4141 | 0.2974 |

The model performed best on Low-priority tickets. High-priority recall was particularly weak.

The confusion matrix showed substantial confusion between High, Medium and Urgent categories.

---

## 6. Priority Threshold Analysis

Class-specific decision thresholds were optimized using validation Macro-F1.

Selected thresholds:

| Priority | Threshold |
|---|---:|
| High | 0.20 |
| Low | 0.20 |
| Medium | 0.15 |
| Urgent | 0.30 |

### Baseline versus tuned test results

| Metric | Baseline | Tuned |
|---|---:|---:|
| Accuracy | 0.4478 | 0.4732 |
| Macro-F1 | 0.4096 | 0.4242 |
| Weighted-F1 | 0.4330 | 0.4566 |

The tuned model improved overall Macro-F1 by approximately 1.46 percentage points.

### Tuned per-class F1

| Priority | Baseline F1 | Tuned F1 |
|---|---:|---:|
| High | 0.2538 | 0.4000 |
| Low | 0.6294 | 0.6300 |
| Medium | 0.4577 | 0.4700 |
| Urgent | 0.2974 | 0.2000 |

**Interpretation:** Threshold adjustment improved High and Medium classification but reduced Urgent-class F1. The aggregate improvement therefore does not establish that the tuned model is safer for operational escalation.

---

## 7. Priority Error Analysis

The tuned model produced 11,716 incorrect predictions out of 22,242 test tickets.

Error rate: 52.68%.

Most frequent error patterns:

| Actual | Predicted | Errors |
|---|---|---:|
| Medium | Low | 2,228 |
| High | Medium | 1,876 |
| Low | Medium | 1,507 |
| Urgent | High | 1,132 |
| Medium | High | 1,129 |
| High | Urgent | 1,012 |
| High | Low | 922 |
| Urgent | Medium | 801 |

Ticket examples suggested that issue descriptions do not always communicate business impact, SLA requirements or urgency explicitly.

The model may need structured context such as affected-user count, business impact and escalation requirements.

---

## 8. Main Findings

1. TF-IDF provides a strong baseline for the category and assigned-team tasks in this dataset.
2. Category classification achieved perfect scores, requiring external validation.
3. Priority classification is substantially more challenging.
4. Class weighting improved priority Macro-F1 compared with ordinary Logistic Regression.
5. Threshold tuning improved aggregate priority Macro-F1 but reduced Urgent-class F1.
6. Error analysis identified recurring confusion between adjacent priority levels.
7. Conflicting labels for identical descriptions represent an important data-quality concern.

---

## 9. Limitations and Risks

- Exact-description isolation does not guarantee complete near-duplicate isolation.
- The MinHash near-duplicate investigation was a limited pilot, not a fully validated solution.
- Category performance may be affected by synthetic or highly structured data patterns.
- Priority labels showed substantial exact-description conflicts.
- Text-only classification lacks important business-impact and SLA context.
- Results from these experiments do not establish production readiness.
- The test results have been inspected across multiple baseline comparisons and follow-up experiments; they should be treated as experimental evaluation results rather than a pristine, untouched final benchmark.

---

## 10. Conclusion

Week 2 successfully implemented text preprocessing, exact-description-aware chronological splitting, TF-IDF baseline models, class imbalance comparisons, priority threshold tuning and error analysis.

The strongest baseline result was category classification, with perfect test Macro-F1, although further independent validation is necessary.

Assigned-team classification achieved a test Macro-F1 of 0.7874 with balanced Logistic Regression.

Priority classification achieved a tuned test Macro-F1 of 0.4242, highlighting the difficulty of predicting operational priority from ticket descriptions alone.

The project has established a reproducible experimental baseline and identified key areas for improvement, including label consistency, near-duplicate validation, business-context features and external evaluation.

**Overall assessment:** Week 2 baseline experiments and core evaluation activities have been completed. Remaining limitations are documented and should be addressed before any production deployment.


# Additional Evaluation Results


## 11. Per-Class Metrics for All Targets


### Category

| Class                   | precision | recall | f1-score | support |
| ----------------------- | --------- | ------ | -------- | ------- |
| Account Management      | 1.0000    | 1.0000 | 1.0000   | 4161    |
| Authentication & Access | 1.0000    | 1.0000 | 1.0000   | 3755    |
| Billing                 | 1.0000    | 1.0000 | 1.0000   | 3870    |
| Bugs & Errors           | 1.0000    | 1.0000 | 1.0000   | 3762    |
| Data Sync               | 1.0000    | 1.0000 | 1.0000   | 3671    |
| Integrations & API      | 1.0000    | 1.0000 | 1.0000   | 3748    |
| Onboarding & How-To     | 1.0000    | 1.0000 | 1.0000   | 3599    |
| Performance             | 1.0000    | 1.0000 | 1.0000   | 3682    |
| Refunds                 | 1.0000    | 1.0000 | 1.0000   | 3802    |
| Security                | 1.0000    | 1.0000 | 1.0000   | 3863    |
| Subscription            | 1.0000    | 1.0000 | 1.0000   | 3693    |

### Priority

| Class  | precision | recall | f1-score | support |
| ------ | --------- | ------ | -------- | ------- |
| High   | 0.4471    | 0.1772 | 0.2538   | 5893    |
| Low    | 0.5677    | 0.7062 | 0.6294   | 6270    |
| Medium | 0.4592    | 0.4562 | 0.4577   | 7435    |
| Urgent | 0.2319    | 0.4141 | 0.2974   | 2644    |

### Assigned Team

| Class          | precision | recall | f1-score | support |
| -------------- | --------- | ------ | -------- | ------- |
| Billing        | 0.8948    | 1.0000 | 0.9445   | 5063    |
| Engineering    | 0.6709    | 0.9097 | 0.7723   | 6945    |
| Security       | 0.8792    | 1.0000 | 0.9357   | 2512    |
| Tier 1 Support | 0.9281    | 0.8494 | 0.8870   | 9998    |
| Tier 2 Support | 0.5519    | 0.3107 | 0.3976   | 5867    |


## 12. Row-Normalized Confusion Matrices


### Category

Each row represents an actual class. Values show the percentage predicted into each class.

| Actual class            | Account Management | Authentication & Access | Billing | Bugs & Errors | Data Sync | Integrations & API | Onboarding & How-To | Performance | Refunds | Security | Subscription |
| ----------------------- | ------------------ | ----------------------- | ------- | ------------- | --------- | ------------------ | ------------------- | ----------- | ------- | -------- | ------------ |
| Account Management      | 100.0              | 0.0                     | 0.0     | 0.0           | 0.0       | 0.0                | 0.0                 | 0.0         | 0.0     | 0.0      | 0.0          |
| Authentication & Access | 0.0                | 100.0                   | 0.0     | 0.0           | 0.0       | 0.0                | 0.0                 | 0.0         | 0.0     | 0.0      | 0.0          |
| Billing                 | 0.0                | 0.0                     | 100.0   | 0.0           | 0.0       | 0.0                | 0.0                 | 0.0         | 0.0     | 0.0      | 0.0          |
| Bugs & Errors           | 0.0                | 0.0                     | 0.0     | 100.0         | 0.0       | 0.0                | 0.0                 | 0.0         | 0.0     | 0.0      | 0.0          |
| Data Sync               | 0.0                | 0.0                     | 0.0     | 0.0           | 100.0     | 0.0                | 0.0                 | 0.0         | 0.0     | 0.0      | 0.0          |
| Integrations & API      | 0.0                | 0.0                     | 0.0     | 0.0           | 0.0       | 100.0              | 0.0                 | 0.0         | 0.0     | 0.0      | 0.0          |
| Onboarding & How-To     | 0.0                | 0.0                     | 0.0     | 0.0           | 0.0       | 0.0                | 100.0               | 0.0         | 0.0     | 0.0      | 0.0          |
| Performance             | 0.0                | 0.0                     | 0.0     | 0.0           | 0.0       | 0.0                | 0.0                 | 100.0       | 0.0     | 0.0      | 0.0          |
| Refunds                 | 0.0                | 0.0                     | 0.0     | 0.0           | 0.0       | 0.0                | 0.0                 | 0.0         | 100.0   | 0.0      | 0.0          |
| Security                | 0.0                | 0.0                     | 0.0     | 0.0           | 0.0       | 0.0                | 0.0                 | 0.0         | 0.0     | 100.0    | 0.0          |
| Subscription            | 0.0                | 0.0                     | 0.0     | 0.0           | 0.0       | 0.0                | 0.0                 | 0.0         | 0.0     | 0.0      | 100.0        |

### Priority

Each row represents an actual class. Values show the percentage predicted into each class.

| Actual class | High  | Low   | Medium | Urgent |
| ------------ | ----- | ----- | ------ | ------ |
| High         | 17.72 | 15.65 | 30.34  | 36.3   |
| Low          | 2.12  | 70.62 | 23.01  | 4.24   |
| Medium       | 7.99  | 29.97 | 45.62  | 16.42  |
| Urgent       | 21.33 | 8.4   | 28.86  | 41.41  |

**Top five confused pairs (raw error counts):**

| actual | predicted | count |
| ------ | --------- | ----- |
| Medium | Low       | 2228  |
| High   | Urgent    | 2139  |
| High   | Medium    | 1788  |
| Low    | Medium    | 1443  |
| Medium | Urgent    | 1221  |

### Assigned Team

Each row represents an actual class. Values show the percentage predicted into each class.

| Actual class   | Billing | Engineering | Security | Tier 1 Support | Tier 2 Support |
| -------------- | ------- | ----------- | -------- | -------------- | -------------- |
| Billing        | 100.0   | 0.0         | 0.0      | 0.0            | 0.0            |
| Engineering    | 0.0     | 90.97       | 0.0      | 0.0            | 9.03           |
| Security       | 0.0     | 0.0         | 100.0    | 0.0            | 0.0            |
| Tier 1 Support | 0.0     | 6.53        | 0.0      | 84.94          | 8.53           |
| Tier 2 Support | 10.14   | 41.69       | 5.88     | 11.22          | 31.07          |

**Top five confused pairs (raw error counts):**

| actual         | predicted      | count |
| -------------- | -------------- | ----- |
| Tier 2 Support | Engineering    | 2446  |
| Tier 1 Support | Tier 2 Support | 853   |
| Tier 2 Support | Tier 1 Support | 658   |
| Tier 1 Support | Engineering    | 653   |
| Engineering    | Tier 2 Support | 627   |


## 13. Class-Weight Comparison


### Category

- Ordinary Logistic Regression test Macro-F1: 1.0000
- Balanced Logistic Regression test Macro-F1: 1.0000
- Ordinary test accuracy: 1.0000
- Balanced test accuracy: 1.0000


### Priority

- Ordinary Logistic Regression test Macro-F1: 0.3962
- Balanced Logistic Regression test Macro-F1: 0.4096
- Ordinary test accuracy: 0.4964
- Balanced test accuracy: 0.4478

- Urgent recall, ordinary: 0.0004
- Urgent recall, balanced: 0.4141


### Assigned Team

- Ordinary Logistic Regression test Macro-F1: 0.7291
- Balanced Logistic Regression test Macro-F1: 0.7874
- Ordinary test accuracy: 0.7866
- Balanced test accuracy: 0.7967

- Tier 2 Support recall, ordinary: 0.0559
- Tier 2 Support recall, balanced: 0.3107


**Interpretation:** Class weighting must be assessed using both aggregate Macro-F1 and minority-class recall. An improvement in one metric does not guarantee improvement in every class.

