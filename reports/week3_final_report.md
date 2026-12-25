# Week 3 — Final Project Progress Report

**Project:** Enterprise AI IT Support Ticket Intelligence  
**Week:** 3  
**Focus:** Transformer-Based Classification, Model Evaluation, Ticket Triage and Resolution-Time Prediction

## 1. Executive Summary

During Week 3, the project progressed from traditional text classification baselines to transformer-based experiments and resolution-time prediction.

The work focused on evaluating Sentence Transformer embeddings, fine-tuning DistilBERT, comparing classification models, investigating confidence-based ticket routing and developing regression models for ticket resolution-time estimation.

The experiments established useful baselines and identified several model reliability limitations that must be considered before deployment.

## 2. Work Completed

### 2.1 Sentence Transformer Experiments

- Generated contextual text embeddings using Sentence Transformers.
- Evaluated MiniLM-based classification for assigned-team prediction.
- Compared contextual embeddings against TF-IDF features.
- Investigated class-level classification performance.

### 2.2 DistilBERT Fine-Tuning

- Fine-tuned DistilBERT for 11-class ticket category classification.
- Used the official Week 2 training and validation datasets.
- Evaluated accuracy, Macro-F1 and Weighted-F1.
- Saved the model, tokenizer and evaluation artifacts.

The model achieved 100% validation accuracy and Macro-F1 on the supplied dataset. These results remain experimental because independent validation is still required.

### 2.3 Model Comparison

Compared TF-IDF and MiniLM for assigned-team classification using the same official validation population.

TF-IDF achieved Macro-F1 of 0.7820, while MiniLM achieved 0.7786.

The results show that a more computationally expensive representation does not necessarily improve classification performance.

### 2.4 Confidence-Based Ticket Triage

- Evaluated multiple confidence thresholds.
- Measured automatic-routing coverage.
- Calculated accepted prediction accuracy and error.
- Analysed per-class acceptance and rejection.
- Evaluated urgent-ticket handling.
- Simulated automatic assignment and manual-review decisions.

At a confidence threshold of 0.80, 48.28% of validation tickets were accepted automatically, with 93.62% accuracy among accepted predictions.

### 2.5 Resolution-Time Prediction

Developed regression models to estimate ticket resolution duration using creation-time information.

Compared:
- Median Dummy Regressor
- Ridge Regression
- Log-Target Ridge Regression

The log-target Ridge model achieved the lowest MAE of 69.97 hours among the evaluated models.

Long-duration tickets remained difficult to predict accurately.

## 3. Key Results

| Experiment | Main Result |
|---|---|
| TF-IDF assigned-team classification | Macro-F1: 0.7820 |
| MiniLM assigned-team classification | Macro-F1: 0.7786 |
| DistilBERT category classification | Validation Macro-F1: 1.0000 |
| Confidence triage at 0.80 | 48.28% coverage |
| Log-target Ridge regression | MAE: 69.97 hours |

These results come from different experiments and evaluation protocols. They should not be interpreted as one combined benchmark.

## 4. Deliverables and Artifacts

The Week 3 project contains the following work:

- Sentence Transformer experiment notebook
- DistilBERT fine-tuning notebook
- Assigned-team classification notebook
- Model comparison and triage notebook
- Resolution-time regression notebook
- Classification evaluation reports
- Confusion matrices and prediction outputs
- Confidence threshold analysis
- Urgent-ticket safeguard analysis
- Resolution-time regression report
- Data leakage and model reliability log
- Saved model and regression artifacts

## 5. Data Leakage and Model Reliability

Several reliability risks were investigated and documented.

These include:
- Exact-text overlap between training and validation.
- Repeated and structured ticket descriptions.
- Potential synthetic template patterns.
- Class-specific prediction difficulties.
- Availability of features at ticket creation time.
- Exclusion of unresolved tickets from completed-resolution targets.
- Confidence threshold selection and evaluation limitations.

The perfect category classification results require further validation on independently collected real-world tickets.

## 6. Limitations

The current experiments do not establish production readiness.

Key limitations include:

1. Category classification results may be influenced by structured or synthetic dataset patterns.
2. Tier 2 Support remains a difficult assigned-team class.
3. Confidence thresholds create a trade-off between automatic routing and manual-review workload.
4. Urgent-ticket predictions require additional safeguards.
5. Resolution-time regression underestimates long-duration tickets.
6. Some experiment results use different evaluation protocols and cannot be directly compared.

## 7. Week 3 Status

**Core experiments:** Completed.

**Model comparison:** Completed for the verified experiments; priority and assigned-team results use separately identified evaluation protocols.

**Confidence-based triage:** Completed as a validation-based simulation.

**Resolution-time regression:** Completed experimentally.

**Leakage documentation:** Completed as an initial reliability assessment.

**Artifact verification:** Final checks required.

**Production readiness:** Not approved.

### Recommended Next Steps

- Verify the saved model configurations and label mappings.
- Confirm the final regression feature schema and preprocessing version.
- Validate models on independently collected, manually reviewed tickets.
- Improve priority and Tier 2 Support classification.
- Reuse the approved embedding approach in Week 4 semantic search development.

## 8. Final Conclusion

Week 3 established a foundation for transformer-based IT support ticket intelligence.

The experiments covered contextual embeddings, fine-tuned language models, model evaluation, confidence-based ticket triage and resolution-time regression.

The findings demonstrate the importance of comparing models using consistent evaluation protocols and considering reliability, computational cost and human-review requirements rather than relying only on accuracy.

The next development phase should build on the verified artifacts while addressing the documented reliability limitations.