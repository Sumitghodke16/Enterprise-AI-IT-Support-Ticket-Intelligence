# Week 3 — Data Leakage and Model Reliability Log

## 1. Purpose

This document records potential data leakage risks, validation checks, and limitations identified during Week 3 model development.

## 2. DistilBERT Category Classification

**Experiment:** DistilBERT fine-tuning  
**Dataset:** Week 2 official classification splits  
**Training rows:** 194,161  
**Validation rows:** 41,606  
**Validation accuracy:** 1.00  
**Macro-F1:** 1.00  
**Weighted-F1:** 1.00  

The model achieved perfect validation performance. This result requires further investigation before any production claim.

## 3. Exact Text Overlap Audit

- Exact normalized text overlap between training and validation: 0 rows.
- Validation overlap rate: 0%.
- This check did not identify exact duplicate text leakage.

## 4. Template-Level Holdout Audit

A separate experiment used template-level separation.

- Training rows: 187,222
- Validation rows: 48,545
- Training unique templates: 1,920
- Validation unique templates: 480
- Shared templates: 0
- TF-IDF + Logistic Regression accuracy: 1.00
- Macro-F1: 1.00

No shared normalized templates were found. However, perfect performance still requires investigation of synthetic patterns and label-related wording.

## 5. Category Name in Text Audit

- Training text category-name mention rate: 7.845%
- Validation text category-name mention rate: 7.895%

Category-name mentions were not evenly distributed. For example, Billing mentions appeared in 33.90% of Billing validation records.

This may provide a useful classification signal, but it does not independently explain the perfect model performance.

## 6. Additional Reliability Risks

- Synthetic or highly structured ticket descriptions may contain strong category-specific patterns.
- Distinct templates may still share semantic patterns.
- Random or time-based validation performance may not represent unseen real-world ticket distributions.
- The template-holdout experiment and official split experiment use different dataset populations and must not be compared as if they were identical.

## 7. Conclusion

The experiments demonstrate strong classification results on the supplied dataset. However, the perfect scores should be treated as experimental findings, not proof of production-ready generalization.

Further validation on independently collected real-world tickets, with reviewed labels and distribution checks, is required before deployment.

## 8. Week 3 Decision

**Status:** Reliability investigation documented.

**Production approval:** Not granted.

**Recommended next step:** Evaluate on an independently sourced, manually reviewed ticket dataset.