# Week 3 — Model Comparison and Evaluation Report

**Project:** Enterprise AI IT Support Ticket Intelligence  
**Phase:** Week 3 — Transformer Experiments, Model Evaluation and Ticket Triage

## 1. Objective

The objective of Week 3 was to evaluate whether transformer-based text representations and fine-tuned language models improve IT support ticket classification compared with the TF-IDF baselines developed in Week 2.

The experiments covered:
- Category classification
- Priority classification
- Assigned-team classification
- Confidence-based manual triage
- Resolution-time prediction

## 2. Evaluation Dataset

The official Week 2 classification splits were reused.

| Dataset | Rows |
|---|---:|
| Training | 194,161 |
| Validation | 41,606 |
| Total | 235,767 |

The classification dataset contains ticket text, category, priority, assigned team and cluster information.

Exact normalized text overlap between training and validation was checked for the category audit. No exact text overlap was found.

## 3. Assigned-Team Model Comparison

Two approaches were evaluated on the same official validation split.

| Model | Accuracy | Macro-F1 | Weighted-F1 | Training time (s) | Inference time (s) |
|---|---:|---:|---:|---:|---:|
| TF-IDF + Balanced Logistic Regression | 0.7694 | 0.7820 | 0.7665 | 22.46 | 0.0185 |
| MiniLM + Balanced Logistic Regression | 0.7650 | 0.7786 | 0.7624 | 36.53 | 0.0837 |

### Interpretation

TF-IDF slightly outperformed MiniLM on this assigned-team experiment.

The difference in Macro-F1 was small. MiniLM required additional embedding computation and inference time without demonstrating a performance improvement on this validation split.

Therefore, TF-IDF remains a competitive lightweight baseline for assigned-team classification.

### Class-Level Observations

The Tier 2 Support class was particularly difficult for both approaches. Its F1-score was approximately 0.44 for both models.

This indicates that overall performance alone does not adequately describe the model's ability to handle every team.

## 4. DistilBERT Fine-Tuning — Category Classification

A DistilBERT model was fine-tuned for the 11-class category classification task.

**Training configuration:**
- Base model: `distilbert/distilbert-base-uncased`
- Epochs: 2
- Maximum sequence length: 128
- Learning rate: 2e-5
- Training hardware: NVIDIA Tesla T4
- Training time: approximately 49.33 minutes

### Validation results

| Metric | Result |
|---|---:|
| Accuracy | 1.0000 |
| Macro-F1 | 1.0000 |
| Weighted-F1 | 1.0000 |
| Validation tickets | 41,606 |
| Inference time per ticket | 1.32 ms |

### Reliability limitation

The perfect validation results are unusually strong. Additional investigation is necessary to determine whether the dataset's synthetic wording patterns or label construction make category prediction unusually easy.

The results should be considered experimental performance on the supplied dataset, not evidence of production-ready generalization.

Independent real-world validation is required.

## 5. Template-Holdout Experiment

A separate template-level holdout experiment was performed using TF-IDF and Logistic Regression.

| Metric | Result |
|---|---:|
| Training rows | 187,222 |
| Validation rows | 48,545 |
| Shared templates | 0 |
| Accuracy | 1.0000 |
| Macro-F1 | 1.0000 |
| Weighted-F1 | 1.0000 |

No normalized templates were shared between the training and validation sets in this experiment.

However, perfect performance despite template separation suggests that category information may be strongly encoded in the wording or structure of the supplied dataset.

This experiment is separate from the official Week 2 split and must not be combined with its metrics.

## 6. Confidence-Based Ticket Triage

Confidence thresholds were evaluated for assigned-team classification using 41,606 validation tickets.

| Threshold | Coverage (%) | Manual review (%) | Accepted accuracy (%) | Accepted error (%) |
|---|---:|---:|---:|---:|
| 0.50 | 89.55 | 10.45 | 80.67 | 19.33 |
| 0.60 | 69.55 | 30.45 | 88.16 | 11.84 |
| 0.70 | 60.60 | 39.40 | 90.69 | 9.31 |
| 0.80 | 48.28 | 51.72 | 93.62 | 6.38 |
| 0.90 | 34.13 | 65.87 | 96.40 | 3.60 |
| 0.95 | 19.78 | 80.22 | 98.42 | 1.58 |
| 0.99 | 1.02 | 98.98 | 98.83 | 1.17 |

At the 0.80 threshold:
- Automatically accepted tickets: 20,088
- Manual review tickets: 21,518
- Accepted accuracy: 93.62%

Higher thresholds reduced accepted prediction errors but increased the manual-review workload.

### Urgent-ticket safeguard

The validation data contained 4,899 urgent tickets.

At the 0.80 threshold:
- Automatically accepted urgent tickets: 1,520
- Urgent tickets sent to manual review: 3,379
- Urgent prediction accuracy: 68.14%

A separate final triage policy simulation produced:

| Decision | Tickets | Percentage |
|---|---:|---:|
| Manual review | 23,133 | 55.6% |
| Automatic assignment | 18,473 | 44.4% |

Low-confidence tickets should be reviewed by a human. Urgent tickets require explicit safeguards and must not be silently downgraded.

## 7. Resolution-Time Regression

Resolution time was defined using the timestamp difference:

`resolved_at - created_at`

Three regression approaches were compared.

| Model | MAE (hours) | Median Absolute Error (hours) |
|---|---:|---:|
| Median Dummy Regressor | 81.624 | 26.483 |
| Ridge Regression | 82.308 | 52.803 |
| Log-Target Ridge Regression | 69.968 | 21.251 |

Log-target Ridge Regression performed best among the evaluated models.

However, the model substantially underestimated long-duration tickets. Further feature engineering and independent validation are necessary.

## 8. Overall Findings

1. TF-IDF remained competitive with MiniLM for assigned-team classification.
2. MiniLM did not demonstrate a meaningful performance advantage in this experiment.
3. DistilBERT achieved perfect category validation metrics, but the result requires independent reliability testing.
4. Confidence-based triage can reduce accepted errors at the cost of additional manual review.
5. Urgent tickets require additional safeguards.
6. Log-target Ridge Regression improved resolution-time prediction compared with the median baseline.

## 9. Limitations

- The supplied dataset may contain synthetic or highly structured text patterns.
- Perfect category classification results require independent validation.
- Assigned-team classification remains difficult for Tier 2 Support.
- Confidence scores should not automatically be interpreted as calibrated probabilities.
- Resolution-time predictions underestimate long-duration tickets.
- Results from different split protocols must not be treated as directly comparable.

## 10. Conclusion

Week 3 established transformer experiments, model comparisons, confidence-based triage and resolution-time regression.

TF-IDF remained a strong baseline for assigned-team classification, while the DistilBERT category experiment demonstrated promising results on the supplied dataset.

Further independent validation is necessary before approving any model for production use.


## 6. Assigned-Team Model Comparison — Earlier Experiment

Six classification models were evaluated for assigned-team prediction using an earlier training and validation split.

| Model | Accuracy | Macro-F1 | Weighted-F1 | Training + Prediction Time (sec) |
|---|---:|---:|---:|---:|
| Balanced Logistic Regression | 0.8147 | **0.7982** | 0.7991 | 9.21 |
| Balanced LinearSVC | **0.8224** | 0.7898 | 0.7930 | 27.25 |
| ComplementNB | 0.8200 | 0.7824 | 0.7859 | 5.75 |
| Logistic Regression | 0.7996 | 0.7288 | 0.7341 | 7.97 |
| LinearSVC | 0.7958 | 0.7164 | 0.7223 | 22.65 |
| Dummy Classifier | 0.3398 | 0.1015 | 0.1724 | 3.77 |

### Findings

- Balanced LinearSVC achieved the highest accuracy at 82.24%.
- Balanced Logistic Regression achieved the highest Macro-F1 at 79.82%.
- ComplementNB provided the fastest non-dummy model execution at 5.75 seconds.
- Class balancing improved Macro-F1 compared with the corresponding unbalanced Logistic Regression and LinearSVC models.

### Model Selection

Balanced Logistic Regression was selected as a reasonable candidate because it achieved the highest Macro-F1, indicating stronger aggregate performance across classes.

### Evaluation Scope

These results belong to an earlier assigned-team experiment. They are not directly comparable with the official Week 3 validation experiment containing 194,161 training and 41,606 validation tickets. Results from different splits are reported separately to avoid misleading comparisons.

## Priority Classification — Template-Held-Out Experiment

Priority classification was evaluated using TF-IDF and Sentence Transformer embeddings.

| Metric | TF-IDF + Logistic Regression | MiniLM + Logistic Regression |
|---|---:|---:|
| Accuracy | 0.4667 | 0.4624 |
| Macro-F1 | 0.4251 | 0.4173 |

**Validation samples:** 23,807

### Findings

- TF-IDF achieved slightly higher accuracy and Macro-F1.
- Sentence Transformer embeddings did not improve overall classification performance.
- High and Urgent priority classification remained challenging.
- Urgent-class recall was approximately 0.50 for TF-IDF and 0.54 for MiniLM.

These results belong to a separate template-held-out experiment and are not directly comparable with the official Week 2 validation results.

Priority classification requires further improvement and human oversight before operational use.