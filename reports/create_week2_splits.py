
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

INPUT = ROOT / "data/processed/it_support_tickets_week2_cleaned.csv"
OUT = ROOT / "data/processed"
REPORTS = ROOT / "reports"

required = [
    "ticket_id",
    "created_at",
    "clean_text",
    "category",
    "priority",
    "assigned_team"
]

# 1. Load
df = pd.read_csv(INPUT, usecols=required)

df["created_at"] = pd.to_datetime(
    df["created_at"], errors="coerce"
)

print("Original rows:", len(df))

# 2. Remove unusable rows
before = len(df)

df = df.dropna(subset=required).copy()

print("Rows removed:", before - len(df))

assert df["ticket_id"].is_unique
assert df["clean_text"].str.strip().ne("").all()

# 3. Create exact-description clusters
df["cluster_id"], _ = pd.factorize(
    df["clean_text"], sort=False
)

print("Unique clusters:", df["cluster_id"].nunique())

# 4. Select earliest representative per cluster
df = df.sort_values(
    ["created_at", "ticket_id"]
)

representatives = (
    df.drop_duplicates(
        subset=["cluster_id"],
        keep="first"
    )
    .copy()
)

print("Representative rows:", len(representatives))

# 5. Chronological 70/15/15 split
train_cutoff = representatives["created_at"].quantile(0.70)
val_cutoff = representatives["created_at"].quantile(0.85)

train = representatives[
    representatives["created_at"] <= train_cutoff
].copy()

validation = representatives[
    (representatives["created_at"] > train_cutoff)
    & (representatives["created_at"] <= val_cutoff)
].copy()

test = representatives[
    representatives["created_at"] > val_cutoff
].copy()

# 6. Verify exact clusters do not cross splits
train_ids = set(train["cluster_id"])
val_ids = set(validation["cluster_id"])
test_ids = set(test["cluster_id"])

assert train_ids.isdisjoint(val_ids)
assert train_ids.isdisjoint(test_ids)
assert val_ids.isdisjoint(test_ids)

# 7. Verify chronology
assert train["created_at"].max() <= validation["created_at"].min()
assert validation["created_at"].max() <= test["created_at"].min()

# 8. Save representative datasets
save_cols = required + ["cluster_id"]

train[save_cols].to_csv(
    OUT / "week2_train_clustered.csv", index=False
)

validation[save_cols].to_csv(
    OUT / "week2_validation_clustered.csv", index=False
)

test[save_cols].to_csv(
    OUT / "week2_test_clustered.csv", index=False
)

# 9. Save duplicate audit
representative_ids = set(representatives["ticket_id"])

duplicates = df[
    ~df["ticket_id"].isin(representative_ids)
].copy()

duplicates[save_cols].to_csv(
    OUT / "week2_duplicate_rows_audit.csv", index=False
)

# 10. Create report
summary = []

for name, part in [
    ("Train", train),
    ("Validation", validation),
    ("Test", test)
]:
    summary.append({
        "split": name,
        "rows": len(part),
        "percentage": round(
            len(part) / len(representatives) * 100, 2
        ),
        "unique_clusters": part["cluster_id"].nunique(),
        "start_date": part["created_at"].min(),
        "end_date": part["created_at"].max()
    })

summary = pd.DataFrame(summary)

summary.to_csv(
    REPORTS / "split_summary.csv", index=False
)

print("\nSPLIT SUMMARY")
print(summary.to_string(index=False))

print("\nDuplicate rows retained in audit:", len(duplicates))
print("Cluster separation: PASSED")
print("Chronological ordering: PASSED")
print("All representative rows assigned:", 
      len(train) + len(validation) + len(test) == len(representatives))
