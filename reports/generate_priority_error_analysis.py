
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "processed"
ARTIFACTS = ROOT / "artifacts" / "week2_baselines"
REPORTS = ROOT / "reports"

# Load test data and threshold predictions
test = pd.read_csv(DATA / "week2_priority_test.csv")

predictions = pd.read_csv(
    ARTIFACTS / "priority_threshold_predictions.csv"
)

# Reset index to ensure correct row alignment
test = test.reset_index(drop=True)
predictions = predictions.reset_index(drop=True)

if len(test) != len(predictions):
    raise ValueError("Test and prediction row counts do not match.")

if not (
    test["priority"].astype(str).to_numpy()
    == predictions["actual"].astype(str).to_numpy()
).all():
    raise ValueError("Actual labels do not match the test dataset order.")

# Extract incorrect predictions
errors = test.copy()

errors["predicted_priority"] = predictions["tuned_prediction"]
errors["actual_priority"] = predictions["actual"]

errors = errors[
    errors["actual_priority"] != errors["predicted_priority"]
].copy()

# Categorize priority mistakes
errors["error_type"] = (
    errors["actual_priority"]
    + " -> "
    + errors["predicted_priority"]
)

# Frequency of each error
summary = (
    errors.groupby(
        ["actual_priority", "predicted_priority"]
    )
    .size()
    .reset_index(name="error_count")
    .sort_values("error_count", ascending=False)
)

# Save detailed errors
errors.to_csv(
    ARTIFACTS / "priority_detailed_errors.csv",
    index=False
)

summary.to_csv(
    REPORTS / "priority_error_summary.csv",
    index=False
)

# Save representative examples for the most common errors
top_errors = summary.head(8)

examples = []

for _, row in top_errors.iterrows():
    subset = errors[
        (errors["actual_priority"] == row["actual_priority"])
        & (errors["predicted_priority"] == row["predicted_priority"])
    ]

    for _, ticket in subset.head(5).iterrows():
        examples.append({
        "actual_priority": ticket["actual_priority"],
        "predicted_priority": ticket["predicted_priority"],
        "ticket_id": ticket["ticket_id"],
        "created_at": ticket["created_at"],
        "clean_text": str(ticket["clean_text"])[:500],
    })

examples_df = pd.DataFrame(examples)

examples_df.to_csv(
    REPORTS / "priority_error_examples.csv",
    index=False
)

print("\nPRIORITY ERROR ANALYSIS COMPLETED")
print("Total test tickets:", len(test))
print("Incorrect predictions:", len(errors))
print("\nTOP ERROR PATTERNS:")
print(summary.head(15).to_string(index=False))

print("\nSaved:")
print(ARTIFACTS / "priority_detailed_errors.csv")
print(REPORTS / "priority_error_summary.csv")
print(REPORTS / "priority_error_examples.csv")
