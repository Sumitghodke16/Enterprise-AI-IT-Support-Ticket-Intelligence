# Week 2 — Text Preprocessing and Dataset Preparation

## 1. Project Overview

**Project:** AI-Powered IT Support Ticket Classification & Resolution

**Dataset size:** 1,500,000 support tickets

**Objective:** Prepare ticket descriptions for future NLP classification by applying reusable text preprocessing, validating data quality, investigating duplicate descriptions, and creating a chronological training and testing split.

## 2. Text Preprocessing

A reusable preprocessing module was created at:

`src/ticket_intelligence/text_cleaning.py`

The preprocessing pipeline includes:

- Unicode normalization.
- Lowercase conversion.
- Whitespace normalization.
- Quotation mark normalization.
- Email address masking.
- IPv4 address masking.
- Common credential masking.
- Configured email signature and boilerplate removal.
- Replacement of long numeric sequences with a placeholder.

Original descriptions were preserved separately from cleaned descriptions.

## 3. Preprocessing Validation

The reusable preprocessing module was tested with examples containing emails, IP addresses, passwords, API keys, numeric identifiers, error codes, and email signatures.

**Result:** All 4 dedicated preprocessing test cases passed.

The complete dataset was then processed.

| Validation | Result |
|---|---:|
| Total tickets processed | 1,500,000 |
| Missing original descriptions | 0 |
| Missing cleaned descriptions | 0 |
| Empty cleaned descriptions | 0 |
| Cleaned descriptions containing uppercase | 0 |
| Leading/trailing whitespace | 0 |
| Repeated whitespace | 0 |
| Duplicate ticket IDs | 0 |

The preprocessing audit was saved to:

`artifacts/week2_preprocessing_audit.csv`

The processed dataset was saved to:

`data/processed/it_support_tickets_week2_cleaned.csv`

**PII limitation:** The regular expressions detect selected common patterns only. They do not guarantee detection or removal of every possible form of personal or confidential information.

## 4. Exact Duplicate Analysis

Exact duplicate descriptions were investigated using normalized ticket text.

| Metric | Result |
|---|---:|
| Total tickets | 1,500,000 |
| Unique descriptions | 277,373 |
| Exact duplicate groups | 156,587 |
| Rows in duplicate groups | 1,379,214 |
| Extra duplicate occurrences | 1,222,627 |
| Groups with conflicting categories | 0 |

The analysis found repeated ticket descriptions but no exact duplicate groups with conflicting categories.

Repeated descriptions were retained. No ticket records were deleted.

The duplicate summary was saved to:

`artifacts/week2_exact_duplicate_summary.csv`

## 5. Chronological Train/Test Split

A chronological split was created to simulate future ticket classification.

| Dataset | Records | Date range |
|---|---:|---|
| Training | 878,376 | 2022–2023 |
| Testing | 621,624 | 2024 |

Training percentage: 58.56%

Testing percentage: 41.44%

The chronological separation was validated. No records were lost during the split.

## 6. Seen and Unseen Description Analysis

Testing descriptions were compared with descriptions present in the training dataset.

| Metric | Result |
|---|---:|
| Testing tickets | 621,624 |
| Seen testing tickets | 541,747 |
| Unseen testing tickets | 79,877 |
| Seen ticket percentage | 87.15% |
| Unseen ticket percentage | 12.85% |
| Unique seen descriptions | 114,728 |
| Unique unseen descriptions | 64,069 |

This analysis distinguishes repeated descriptions from descriptions that were not present in training.

## 7. Category Distribution Comparison

All 11 categories were present in both training and testing datasets.

Most category proportions were relatively stable.

The Subscription category decreased from 10.01% in training to 8.87% in testing, a difference of -1.14 percentage points.

This may indicate a change in category distribution over time and should be considered during later model evaluation.

The comparison was saved to:

`artifacts/week2_category_distribution_comparison.csv`

## 8. Dataset Outputs

- `data/processed/it_support_tickets_week2_cleaned.csv`
- `data/processed/week2_train.csv`
- `data/processed/week2_test.csv`
- `artifacts/week2_preprocessing_audit.csv`
- `artifacts/week2_exact_duplicate_summary.csv`
- `artifacts/week2_category_distribution_comparison.csv`
- `artifacts/seen_unseen_category_comparison.csv`

## 9. Week 2 Conclusion

Week 2 established a reusable text preprocessing pipeline and prepared the 1.5-million-record dataset for future NLP experiments.

Text quality checks passed, exact duplicate descriptions were investigated, and a chronological training/testing split was created and validated.

The training and testing datasets preserve the chronological order of tickets. Seen and unseen descriptions were also identified to support more informative future evaluation.

No model training was performed in this phase.

**Status:** Text preprocessing, duplicate analysis, and chronological dataset preparation completed. Final notebook review and repository preparation remain.

### Category Classification Robustness Investigation

**Objective:** Investigate why the initial TF-IDF category classification models achieved perfect test performance.

**Experiments performed:**

1. Checked exact text overlap across training, validation, and test datasets. No exact overlap was found.
2. Checked whether category names appeared directly in ticket descriptions. Direct category-name occurrence was limited.
3. Inspected category-specific terms and representative ticket descriptions. Distinctive issue-related vocabulary was observed across categories.
4. Removed generic greetings, support phrases, closing phrases, and product/platform context in parentheses. The original text column was preserved.

**Results:**

| Metric | Original TF-IDF | Template-cleaned TF-IDF |
|---|---:|---:|
| Test accuracy | 1.0000 | 1.0000 |
| Test Macro-F1 | 1.0000 | 1.0000 |
| TF-IDF features | 2,515 | 1,200 |

**Interpretation:** The category classification performance remained perfect after removing the selected generic template phrases and product context. This suggests that issue-specific vocabulary is highly predictive of category labels in the available dataset.

**Limitations:** These experiments do not conclusively rule out target leakage, synthetic data-generation artifacts, or distribution-specific patterns. Further validation on independently collected real-world tickets is required before claiming production-level generalization.