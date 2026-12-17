import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

import pandas as pd
from collections import defaultdict

from src.ticket_intelligence.text_cleaning import clean_ticket_text

INPUT_FILE = "data/processed/it_support_tickets_week2_cleaned.csv"
CHUNK_SIZE = 50_000

counts = defaultdict(int)
total_rows = 0

for chunk in pd.read_csv(
    INPUT_FILE,
    usecols=["issue_description"],
    chunksize=CHUNK_SIZE
):
    for text in chunk["issue_description"]:
        cleaned, audit = clean_ticket_text(text)

        total_rows += 1

        for key, value in audit.items():
            counts[key] += value

    print(f"Processed {total_rows:,} tickets")

print("\nCLEANING AUDIT SUMMARY")
print("=" * 45)
print(f"Total tickets: {total_rows:,}")

for key, value in counts.items():
    print(f"{key}: {value:,}")

print("=" * 45)
