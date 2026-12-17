# Week 2 — Target-Specific Split Report

## Method

Chronological target-specific splits were generated from representative records of exact-description groups.

These records represent unique-description representatives, not all original 1.5 million ticket rows.

## Split results

## Category

| Split | Records | Unique descriptions | Missing dates | Start date | End date |
|---|---:|---:|---:|---|---|
| train | 194,161 | 194,161 | 0 | 2022-01-01 | 2023-09-20 |
| validation | 41,606 | 41,606 | 0 | 2023-09-20 | 2024-04-13 |
| test | 41,606 | 41,606 | 0 | 2024-04-13 | 2024-12-30 |

### Exact text overlap checks

- Train vs validation: 0
- Train vs test: 0
- Validation vs test: 0

### Class distributions

#### Train

| Class | Count | Percentage |
|---|---:|---:|
| Account Management | 19,138 | 9.86% |
| Billing | 18,113 | 9.33% |
| Onboarding & How-To | 18,012 | 9.28% |
| Data Sync | 17,924 | 9.23% |
| Authentication & Access | 17,772 | 9.15% |
| Security | 17,529 | 9.03% |
| Subscription | 17,433 | 8.98% |
| Integrations & API | 17,391 | 8.96% |
| Performance | 17,143 | 8.83% |
| Bugs & Errors | 17,077 | 8.80% |
| Refunds | 16,629 | 8.56% |

#### Validation

| Class | Count | Percentage |
|---|---:|---:|
| Account Management | 4,168 | 10.02% |
| Billing | 3,917 | 9.41% |
| Onboarding & How-To | 3,844 | 9.24% |
| Integrations & API | 3,833 | 9.21% |
| Data Sync | 3,797 | 9.13% |
| Subscription | 3,731 | 8.97% |
| Bugs & Errors | 3,710 | 8.92% |
| Performance | 3,707 | 8.91% |
| Security | 3,677 | 8.84% |
| Authentication & Access | 3,669 | 8.82% |
| Refunds | 3,553 | 8.54% |

#### Test

| Class | Count | Percentage |
|---|---:|---:|
| Account Management | 4,161 | 10.00% |
| Billing | 3,870 | 9.30% |
| Security | 3,863 | 9.28% |
| Refunds | 3,802 | 9.14% |
| Bugs & Errors | 3,762 | 9.04% |
| Authentication & Access | 3,755 | 9.03% |
| Integrations & API | 3,748 | 9.01% |
| Subscription | 3,693 | 8.88% |
| Performance | 3,682 | 8.85% |
| Data Sync | 3,671 | 8.82% |
| Onboarding & How-To | 3,599 | 8.65% |

## Priority

| Split | Records | Unique descriptions | Missing dates | Start date | End date |
|---|---:|---:|---:|---|---|
| train | 103,794 | 103,794 | 0 | 2022-01-01 | 2024-03-05 |
| validation | 22,241 | 22,241 | 0 | 2024-03-05 | 2024-07-22 |
| test | 22,242 | 22,242 | 0 | 2024-07-22 | 2024-12-30 |

### Exact text overlap checks

- Train vs validation: 0
- Train vs test: 0
- Validation vs test: 0

### Class distributions

#### Train

| Class | Count | Percentage |
|---|---:|---:|
| Medium | 34,962 | 33.68% |
| Low | 31,098 | 29.96% |
| High | 26,718 | 25.74% |
| Urgent | 11,016 | 10.61% |

#### Validation

| Class | Count | Percentage |
|---|---:|---:|
| Medium | 7,496 | 33.70% |
| Low | 6,397 | 28.76% |
| High | 5,868 | 26.38% |
| Urgent | 2,480 | 11.15% |

#### Test

| Class | Count | Percentage |
|---|---:|---:|
| Medium | 7,435 | 33.43% |
| Low | 6,270 | 28.19% |
| High | 5,893 | 26.49% |
| Urgent | 2,644 | 11.89% |

## Assigned Team

| Split | Records | Unique descriptions | Missing dates | Start date | End date |
|---|---:|---:|---:|---|---|
| train | 141,795 | 141,795 | 0 | 2022-01-01 | 2023-12-26 |
| validation | 30,384 | 30,384 | 0 | 2023-12-26 | 2024-06-05 |
| test | 30,385 | 30,385 | 0 | 2024-06-05 | 2024-12-30 |

### Exact text overlap checks

- Train vs validation: 0
- Train vs test: 0
- Validation vs test: 0

### Class distributions

#### Train

| Class | Count | Percentage |
|---|---:|---:|
| Tier 1 Support | 60,384 | 42.59% |
| Engineering | 34,121 | 24.06% |
| Billing | 25,629 | 18.07% |
| Security | 11,583 | 8.17% |
| Tier 2 Support | 10,078 | 7.11% |

#### Validation

| Class | Count | Percentage |
|---|---:|---:|
| Tier 1 Support | 10,325 | 33.98% |
| Engineering | 6,895 | 22.69% |
| Tier 2 Support | 5,457 | 17.96% |
| Billing | 5,230 | 17.21% |
| Security | 2,477 | 8.15% |

#### Test

| Class | Count | Percentage |
|---|---:|---:|
| Tier 1 Support | 9,998 | 32.90% |
| Engineering | 6,945 | 22.86% |
| Tier 2 Support | 5,867 | 19.31% |
| Billing | 5,063 | 16.66% |
| Security | 2,512 | 8.27% |

## Limitations

- Exact cleaned-text overlap checks do not prove that near-duplicate descriptions are separated.
- The MinHash near-duplicate experiment covered only a 10,000-description pilot sample.
- Conflicting labels were excluded from the priority and assigned-team target-specific datasets.
- The earliest representative strategy may introduce selection bias.
- Missing timestamps in the original data must be separately audited; the split files alone cannot establish the total number of original rows dropped.

## Conclusion

The report documents the supplied target-specific split files. It does not claim full near-duplicate isolation.