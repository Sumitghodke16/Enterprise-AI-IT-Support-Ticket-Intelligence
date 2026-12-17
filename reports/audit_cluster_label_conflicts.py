
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

INPUT = ROOT / "data/processed/it_support_tickets_week2_cleaned.csv"
OUT = ROOT / "reports"

df = pd.read_csv(
    INPUT,
    usecols=[
        "ticket_id",
        "clean_text",
        "category",
        "priority",
        "assigned_team"
    ]
)

# Count distinct labels within each exact-description cluster
audit = (
    df.groupby("clean_text")
    .agg(
        ticket_count=("ticket_id", "size"),
        category_variants=("category", "nunique"),
        priority_variants=("priority", "nunique"),
        assigned_team_variants=("assigned_team", "nunique")
    )
    .reset_index()
)

# Flag conflicting labels
audit["category_conflict"] = audit["category_variants"] > 1
audit["priority_conflict"] = audit["priority_variants"] > 1
audit["assigned_team_conflict"] = (
    audit["assigned_team_variants"] > 1
)

audit["any_label_conflict"] = audit[
    [
        "category_conflict",
        "priority_conflict",
        "assigned_team_conflict"
    ]
].any(axis=1)

print("UNIQUE DESCRIPTION GROUPS:", len(audit))
print("\nCONFLICTING GROUPS")

for column in [
    "category_conflict",
    "priority_conflict",
    "assigned_team_conflict",
    "any_label_conflict"
]:
    print(
        column,
        ":",
        int(audit[column].sum())
    )

# Save only aggregate audit information, not ticket text
audit.drop(columns=["clean_text"]).to_csv(
    OUT / "cluster_label_conflict_summary.csv",
    index=False
)

print("\nAudit saved successfully.")
