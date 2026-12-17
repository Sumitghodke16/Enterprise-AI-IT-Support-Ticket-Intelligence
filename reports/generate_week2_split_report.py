
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "processed"
REPORTS = ROOT / "reports"

TARGETS = ["category", "priority", "assigned_team"]
SPLITS = ["train", "validation", "test"]

def load_split(target, split):
    path = DATA / f"week2_{target}_{split}.csv"

    if not path.exists():
        raise FileNotFoundError(f"Missing split file: {path}")

    df = pd.read_csv(path)

    required = {"ticket_id", "created_at", "clean_text", target}
    missing = required - set(df.columns)

    if missing:
        raise ValueError(f"{path.name} missing columns: {missing}")

    df["created_at"] = pd.to_datetime(
        df["created_at"], errors="coerce"
    )

    return df


def inspect_target(target):
    frames = {
        split: load_split(target, split)
        for split in SPLITS
    }

    lines = [
        f"## {target.replace('_', ' ').title()}",
        "",
        "| Split | Records | Unique descriptions | Missing dates | Start date | End date |",
        "|---|---:|---:|---:|---|---|"
    ]

    for split, df in frames.items():
        dates = df["created_at"].dropna()

        start = dates.min().date() if len(dates) else "Unavailable"
        end = dates.max().date() if len(dates) else "Unavailable"

        lines.append(
            f"| {split} | {len(df):,} | "
            f"{df['clean_text'].nunique():,} | "
            f"{df['created_at'].isna().sum():,} | "
            f"{start} | {end} |"
        )

    # Exact cleaned-text overlap checks
    text_sets = {
        split: set(df["clean_text"].dropna())
        for split, df in frames.items()
    }

    overlap_train_val = text_sets["train"] & text_sets["validation"]
    overlap_train_test = text_sets["train"] & text_sets["test"]
    overlap_val_test = text_sets["validation"] & text_sets["test"]

    lines += [
        "",
        "### Exact text overlap checks",
        "",
        f"- Train vs validation: {len(overlap_train_val):,}",
        f"- Train vs test: {len(overlap_train_test):,}",
        f"- Validation vs test: {len(overlap_val_test):,}",
        "",
        "### Class distributions",
        ""
    ]

    distribution_rows = []

    for split, df in frames.items():
        counts = df[target].value_counts(dropna=False)

        lines += [
            f"#### {split.title()}",
            "",
            "| Class | Count | Percentage |",
            "|---|---:|---:|"
        ]

        for label, count in counts.items():
            pct = count / len(df) * 100 if len(df) else 0

            lines.append(
                f"| {label} | {count:,} | {pct:.2f}% |"
            )

            distribution_rows.append({
                "target": target,
                "split": split,
                "class": str(label),
                "count": int(count),
                "percentage": round(pct, 2)
            })

        lines.append("")

    return lines, distribution_rows


def main():
    REPORTS.mkdir(parents=True, exist_ok=True)

    report = [
        "# Week 2 — Target-Specific Split Report",
        "",
        "## Method",
        "",
        "Chronological target-specific splits were generated from "
        "representative records of exact-description groups.",
        "",
        "These records represent unique-description representatives, "
        "not all original 1.5 million ticket rows.",
        "",
        "## Split results",
        ""
    ]

    all_distributions = []

    for target in TARGETS:
        lines, distributions = inspect_target(target)
        report.extend(lines)
        all_distributions.extend(distributions)

    report += [
        "## Limitations",
        "",
        "- Exact cleaned-text overlap checks do not prove that "
        "near-duplicate descriptions are separated.",
        "- The MinHash near-duplicate experiment covered only a "
        "10,000-description pilot sample.",
        "- Conflicting labels were excluded from the priority and "
        "assigned-team target-specific datasets.",
        "- The earliest representative strategy may introduce "
        "selection bias.",
        "- Missing timestamps in the original data must be separately "
        "audited; the split files alone cannot establish the total "
        "number of original rows dropped.",
        "",
        "## Conclusion",
        "",
        "The report documents the supplied target-specific split files. "
        "It does not claim full near-duplicate isolation."
    ]

    output = REPORTS / "split_report.md"
    output.write_text("\n".join(report), encoding="utf-8")

    distribution_path = REPORTS / "split_label_distributions.csv"
    pd.DataFrame(all_distributions).to_csv(
        distribution_path, index=False
    )

    print(f"Created: {output}")
    print(f"Created: {distribution_path}")


if __name__ == "__main__":
    main()
