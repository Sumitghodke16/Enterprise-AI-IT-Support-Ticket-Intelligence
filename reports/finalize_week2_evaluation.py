
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
ARTIFACTS = ROOT / "artifacts" / "week2_baselines"
REPORT = ROOT / "reports" / "metrics_report.md"
COMPARISON = ROOT / "reports" / "week2_model_comparison.csv"

TARGETS = {
    "category": {
        "model": "Logistic_Regression"
    },
    "priority": {
        "model": "Logistic_Regression_Balanced"
    },
    "assigned_team": {
        "model": "Logistic_Regression_Balanced"
    }
}

AGGREGATE_ROWS = [
    "accuracy",
    "macro avg",
    "weighted avg"
]


# --------------------------------------------------
# 1. Read and validate files
# --------------------------------------------------

def read_indexed_csv(path):
    if not path.exists():
        raise FileNotFoundError(f"Required file not found: {path}")

    return pd.read_csv(path, index_col=0)


def metric_file(target, model):
    path = ARTIFACTS / f"{target}_{model}_per_class_metrics.csv"
    df = read_indexed_csv(path)

    required = {"precision", "recall", "f1-score", "support"}

    if not required.issubset(df.columns):
        raise ValueError(
            f"Unexpected metric columns in {path}. "
            f"Found: {df.columns.tolist()}"
        )

    return df


def confusion_file(target, model):
    path = ARTIFACTS / f"{target}_{model}_confusion_matrix.csv"
    return read_indexed_csv(path)


# --------------------------------------------------
# 2. Markdown table generator
# --------------------------------------------------

def markdown_table(df):
    """Convert a DataFrame into a Markdown table without tabulate."""

    df = df.copy()

    headers = [str(col) for col in df.columns]
    rows = df.astype(str).values.tolist()

    if not headers:
        return ""

    widths = []

    for i, header in enumerate(headers):
        width = max(
            len(header),
            *(len(row[i]) for row in rows)
        )
        widths.append(width)

    header_line = "| " + " | ".join(
        headers[i].ljust(widths[i])
        for i in range(len(headers))
    ) + " |"

    separator = "| " + " | ".join(
        "-" * widths[i]
        for i in range(len(headers))
    ) + " |"

    data_lines = [
        "| " + " | ".join(
            row[i].ljust(widths[i])
            for i in range(len(headers))
        ) + " |"
        for row in rows
    ]

    return "\n".join([header_line, separator] + data_lines)


# --------------------------------------------------
# 3. Per-class metrics with class names
# --------------------------------------------------

def per_class_display(df):
    """Keep actual class rows and preserve class labels."""

    display = df.loc[
        ~df.index.astype(str).str.lower().isin(AGGREGATE_ROWS)
    ].copy()

    display.index.name = "Class"
    display = display.reset_index()

    for col in ["precision", "recall", "f1-score"]:
        display[col] = display[col].astype(float).map(
            lambda value: f"{value:.4f}"
        )

    display["support"] = display["support"].astype(int)

    return display


# --------------------------------------------------
# 4. Confusion matrix validation and normalization
# --------------------------------------------------

def validate_confusion_matrix(cm, target):
    cm = cm.apply(pd.to_numeric, errors="raise")

    if list(cm.index) != list(cm.columns):
        raise ValueError(
            f"Class labels do not match between rows and columns "
            f"for {target}."
        )

    if (cm.values < 0).any():
        raise ValueError(
            f"Negative confusion matrix values found for {target}."
        )

    row_totals = cm.sum(axis=1)

    if (row_totals == 0).any():
        raise ValueError(
            f"Zero-support class found in {target} confusion matrix."
        )

    return cm


def save_normalized_confusion_matrix(cm, target, model):
    normalized = cm.div(cm.sum(axis=1), axis=0)

    output = (
        ARTIFACTS /
        f"{target}_{model}_confusion_matrix_normalized.csv"
    )

    # Add an explicit name for the actual-class index.
    normalized.index.name = "actual_class"

    normalized.to_csv(output, float_format="%.6f")

    return normalized


# --------------------------------------------------
# 5. Extract top confusion pairs
# --------------------------------------------------

def get_top_confusion_pairs(cm, target, top_n=5):
    pairs = []

    for actual in cm.index:
        for predicted in cm.columns:

            if actual == predicted:
                continue

            count = int(cm.loc[actual, predicted])

            if count > 0:
                pairs.append({
                    "actual": actual,
                    "predicted": predicted,
                    "count": count
                })

    if not pairs:
        return pd.DataFrame(
            columns=["actual", "predicted", "count"]
        )

    result = pd.DataFrame(pairs)

    return result.sort_values(
        "count",
        ascending=False
    ).head(top_n)


# --------------------------------------------------
# 6. Build additional evaluation sections
# --------------------------------------------------

def build_per_class_section(sections):

    sections.append(
        "\n## 11. Per-Class Metrics for All Targets\n"
    )

    for target, config in TARGETS.items():

        model = config["model"]
        df = metric_file(target, model)

        display = per_class_display(df)

        sections.append(
            f"\n### {target.replace('_', ' ').title()}\n"
        )

        sections.append(markdown_table(display))


def build_confusion_section(sections, matrix_summaries):

    sections.append(
        "\n\n## 12. Row-Normalized Confusion Matrices\n"
    )

    for target, config in TARGETS.items():

        model = config["model"]

        cm = confusion_file(target, model)
        cm = validate_confusion_matrix(cm, target)

        normalized = save_normalized_confusion_matrix(
            cm,
            target,
            model
        )

        display = (normalized * 100).round(2)

        # Preserve the actual class names as a visible column.
        display.index.name = "Actual class"
        display = display.reset_index()

        sections.append(
            f"\n### {target.replace('_', ' ').title()}\n"
        )

        sections.append(
            "Each row represents an actual class. "
            "Values show the percentage predicted into each class.\n"
        )

        sections.append(markdown_table(display))

        pairs_df = get_top_confusion_pairs(cm, target)

        if not pairs_df.empty:

            sections.append(
                "\n**Top five confused pairs (raw error counts):**\n"
            )

            sections.append(markdown_table(pairs_df))

            for _, row in pairs_df.iterrows():

                matrix_summaries.append({
                    "target": target,
                    "actual": row["actual"],
                    "predicted": row["predicted"],
                    "errors": int(row["count"])
                })


# --------------------------------------------------
# 7. Class-weight comparison
# --------------------------------------------------

def build_class_weight_section(sections):

    sections.append(
        "\n\n## 13. Class-Weight Comparison\n"
    )

    if not COMPARISON.exists():
        raise FileNotFoundError(COMPARISON)

    comparison = pd.read_csv(COMPARISON)

    required = {
        "target",
        "model",
        "test_macro_f1",
        "test_accuracy"
    }

    if not required.issubset(comparison.columns):
        raise ValueError(
            "Model comparison CSV is missing required columns."
        )

    for target in TARGETS:

        ordinary = comparison[
            (comparison["target"] == target) &
            (comparison["model"] == "Logistic_Regression")
        ]

        balanced = comparison[
            (comparison["target"] == target) &
            (comparison["model"] == "Logistic_Regression_Balanced")
        ]

        sections.append(
            f"\n### {target.replace('_', ' ').title()}\n"
        )

        if ordinary.empty or balanced.empty:

            sections.append(
                "Class-weight comparison is unavailable for this target.\n"
            )
            continue

        ordinary = ordinary.iloc[0]
        balanced = balanced.iloc[0]

        sections.append(
            f"- Ordinary Logistic Regression test Macro-F1: "
            f"{ordinary['test_macro_f1']:.4f}\n"
            f"- Balanced Logistic Regression test Macro-F1: "
            f"{balanced['test_macro_f1']:.4f}\n"
            f"- Ordinary test accuracy: "
            f"{ordinary['test_accuracy']:.4f}\n"
            f"- Balanced test accuracy: "
            f"{balanced['test_accuracy']:.4f}\n"
        )

        if target in ["priority", "assigned_team"]:

            ordinary_metrics = metric_file(
                target,
                "Logistic_Regression"
            )

            balanced_metrics = metric_file(
                target,
                "Logistic_Regression_Balanced"
            )

            rare_class = (
                "Urgent"
                if target == "priority"
                else "Tier 2 Support"
            )

            if (
                rare_class in ordinary_metrics.index
                and rare_class in balanced_metrics.index
            ):

                sections.append(
                    f"- {rare_class} recall, ordinary: "
                    f"{ordinary_metrics.loc[rare_class, 'recall']:.4f}\n"
                    f"- {rare_class} recall, balanced: "
                    f"{balanced_metrics.loc[rare_class, 'recall']:.4f}\n"
                )

    sections.append(
        "\n**Interpretation:** Class weighting must be assessed "
        "using both aggregate Macro-F1 and minority-class recall. "
        "An improvement in one metric does not guarantee improvement "
        "in every class.\n"
    )


# --------------------------------------------------
# 8. Main execution
# --------------------------------------------------

def main():

    if not REPORT.exists():
        raise FileNotFoundError(REPORT)

    sections = []
    matrix_summaries = []

    sections.append(
        "\n\n# Additional Evaluation Results\n"
    )

    # Generate all evaluation sections.
    build_per_class_section(sections)

    build_confusion_section(
        sections,
        matrix_summaries
    )

    build_class_weight_section(sections)

    # Generate cross-target confusion error CSV.
    error_output = (
        ROOT / "reports" / "all_target_confusion_errors.csv"
    )

    error_summary = pd.DataFrame(
        matrix_summaries,
        columns=["target", "actual", "predicted", "errors"]
    )

    error_summary.to_csv(
        error_output,
        index=False
    )

    # Update report idempotently.
    existing = REPORT.read_text(encoding="utf-8")

    marker = "\n\n# Additional Evaluation Results\n"

    if marker in existing:
        existing = existing.split(marker)[0]

    REPORT.write_text(
        existing.rstrip() +
        "\n" +
        "\n".join(sections) +
        "\n",
        encoding="utf-8"
    )

    print("\nWeek 2 evaluation report updated successfully.")

    print("\nGenerated normalized matrices:")

    for target, config in TARGETS.items():

        model = config["model"]

        print(
            ARTIFACTS /
            f"{target}_{model}_confusion_matrix_normalized.csv"
        )

    print("\nGenerated error summary:")
    print(error_output)

    print("\nUpdated report:")
    print(REPORT)


if __name__ == "__main__":
    main()
