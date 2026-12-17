
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

INPUT = ROOT / "data/processed/it_support_tickets_week2_cleaned.csv"
OUTPUT = ROOT / "data/processed"
REPORTS = ROOT / "reports"

TARGETS = ["category", "priority", "assigned_team"]

df = pd.read_csv(
    INPUT,
    usecols=[
        "ticket_id",
        "created_at",
        "clean_text",
        *TARGETS
    ]
)

df["created_at"] = pd.to_datetime(
    df["created_at"], errors="coerce"
)

df = df.dropna(
    subset=["ticket_id", "created_at", "clean_text", *TARGETS]
).copy()

assert df["ticket_id"].is_unique

# Assign one stable ID to every exact cleaned description.
df["cluster_id"], _ = pd.factorize(
    df["clean_text"], sort=False
)

df = df.sort_values(
    ["created_at", "ticket_id"]
).copy()

all_reports = []

for target in TARGETS:

    print("\n" + "=" * 55)
    print("TARGET:", target)

    # Find descriptions that have exactly one distinct label.
    label_counts = (
        df.groupby("cluster_id")[target]
        .nunique()
    )

    consistent_ids = label_counts[
        label_counts == 1
    ].index

    conflicting_ids = label_counts[
        label_counts > 1
    ].index

    eligible = df[
        df["cluster_id"].isin(consistent_ids)
    ].copy()

    # Keep earliest ticket per exact-description cluster.
    representatives = eligible.drop_duplicates(
        subset=["cluster_id"],
        keep="first"
    ).copy()

    print("Consistent clusters:", len(representatives))
    print("Conflicting clusters excluded:", len(conflicting_ids))

    # Chronological 70/15/15 split.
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

    # Validate exact cluster separation.
    train_ids = set(train["cluster_id"])
    val_ids = set(validation["cluster_id"])
    test_ids = set(test["cluster_id"])

    assert train_ids.isdisjoint(val_ids)
    assert train_ids.isdisjoint(test_ids)
    assert val_ids.isdisjoint(test_ids)

    # Validate chronological ordering.
    assert train["created_at"].max() <= validation["created_at"].min()
    assert validation["created_at"].max() <= test["created_at"].min()

    # Save target-specific files.
    columns = [
        "ticket_id",
        "created_at",
        "clean_text",
        target,
        "cluster_id"
    ]

    prefix = f"week2_{target}"

    train[columns].to_csv(
        OUTPUT / f"{prefix}_train.csv", index=False
    )

    validation[columns].to_csv(
        OUTPUT / f"{prefix}_validation.csv", index=False
    )

    test[columns].to_csv(
        OUTPUT / f"{prefix}_test.csv", index=False
    )

    for split_name, part in [
        ("train", train),
        ("validation", validation),
        ("test", test)
    ]:
        all_reports.append({
            "target": target,
            "split": split_name,
            "rows": len(part),
            "percentage": round(
                len(part) / len(representatives) * 100, 2
            ),
            "unique_clusters": part["cluster_id"].nunique(),
            "start_date": part["created_at"].min(),
            "end_date": part["created_at"].max()
        })

    print("Train:", len(train))
    print("Validation:", len(validation))
    print("Test:", len(test))
    print("Cluster separation: PASSED")
    print("Chronological ordering: PASSED")

# Save combined split report.
report = pd.DataFrame(all_reports)

report.to_csv(
    REPORTS / "target_specific_split_summary.csv",
    index=False
)

print("\nFINAL TARGET-SPECIFIC SPLIT REPORT")
print(report.to_string(index=False))

print("\nAll target-specific splits created successfully.")
