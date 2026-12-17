# Week 2 — Text Preprocessing and Cleaning Decision Log

## Project
Enterprise AI IT Support Ticket Intelligence

## Dataset
- Original records: 1,500,000
- Input column: `issue_description`
- Output column: `clean_text`
- Output dataset: `data/processed/it_support_tickets_week2_cleaned.csv`
- Reusable module: `src/ticket_intelligence/text_cleaning.py`

## Cleaning decisions and observed audit results

| Operation | Method | Observed affected records | Decision |
|---|---|---:|---|
| Email masking | Regex | 0 | No matches detected |
| IPv4 masking | Regex | 0 | No matches detected |
| Credential masking | Regex | 0 | No matches detected |
| Boilerplate removal | Configured regex | 0 | No changes detected |
| Text normalization | Unicode, quotes, lowercase, whitespace | Not separately measured | Applied by preprocessing pipeline |
| Long numeric normalization | Six or more consecutive digits | Not separately measured | Replace with `<num>` |

Important: The audit reports zero matches for the configured email, IP, credential and boilerplate patterns. It does not prove that the dataset contains no sensitive information.

The audit reports that all 1,500,000 text records changed, but it does not provide a reliable per-operation breakdown. Do not interpret this as 1,500,000 records being affected by every individual cleaning operation.

## Information intentionally preserved

- Technical error codes, including short codes such as HTTP 502.
- Technical terminology.
- Negations such as "not" and "cannot".
- Meaningful ticket descriptions.

## Validation results

| Check | Result |
|---|---:|
| Dataset records processed | 1,500,000 |
| Missing original descriptions | 0 |
| Missing cleaned descriptions | 0 |
| Empty cleaned descriptions | 0 |
| Duplicate ticket IDs | 0 |
| Remaining long numeric sequences | 0 |
| Uppercase cleaned descriptions | 0 |

Ten randomly selected ticket descriptions were reported as manually inspected. Their original issue meaning and visible technical context were preserved in those inspected samples.

## Privacy limitations

Regex-based PII detection is not comprehensive. Personal names and other sensitive information may remain. Manual inspection of ten samples is not proof of complete privacy protection.

The original `issue_description` column was retained. Use `clean_text` as the candidate model input.

## Tests

The current automated test run completed successfully: 13 tests passed.

## Output artifacts

- `data/processed/it_support_tickets_week2_cleaned.csv`
- `artifacts/week2_preprocessing_audit.csv`
- `src/ticket_intelligence/text_cleaning.py`

## Remaining validation

- Review the final preprocessing notebook.
- Confirm that the notebook reproduces the documented audit results.
- Keep raw ticket data and sensitive records out of public Git repositories.

## Conclusion

The reusable preprocessing pipeline and full-dataset preprocessing have been completed. The documented zero-match results apply only to the configured detection patterns and must not be treated as proof that the dataset is free of PII.
