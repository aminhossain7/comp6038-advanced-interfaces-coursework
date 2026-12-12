
import json
import pandas as pd
from pathlib import Path

folder = Path(__file__).resolve().parent

with open(folder / "results.json", encoding="utf-8") as file:
    data = json.load(file)

records = []

for case in data["cases"]:
    for method in ["geometry", "deepseek"]:
        result = case[method]

        records.append({
            "Question_ID": case["id"],
            "Question_Type": case["type"],
            "Question": case["question"],
            "Expected_Answer": case["expected"],
            "Method": method,
            "Actual_Answer": result["answer"],
            "Grade": result["grade"],
            "Response_Time_ms": result.get("request_ms"),
            "Uncertain": result.get("uncertain")
        })

df = pd.DataFrame(records)

df["Grade"] = df["Grade"].str.strip().str.lower()

summary = []

print("GROUP EXPERIMENTAL ANALYSIS")
print("---------------------------")
print(f"Experiment date: {data['date']}")
print(f"Environment: {data['environment']}")
print(f"Layout: {data['layout']}")

for method in ["geometry", "deepseek"]:
    subset = df[df["Method"] == method]

    total = len(subset)
    correct = (subset["Grade"] == "correct").sum()
    incorrect = (subset["Grade"] == "incorrect").sum()
    partial = subset["Grade"].str.contains("partial").sum()

    accuracy = correct / total * 100
    failure_rate = incorrect / total * 100

    times = subset["Response_Time_ms"].dropna()

    print(f"\nMETHOD: {method.upper()}")
    print(f"Total questions: {total}")
    print(f"Correct: {correct}")
    print(f"Partially correct: {partial}")
    print(f"Incorrect: {incorrect}")
    print(f"Accuracy: {accuracy:.2f}%")
    print(f"Failure rate: {failure_rate:.2f}%")

    if not times.empty:
        print(f"Average response time: {times.mean():.2f} ms")
        print(f"Median response time: {times.median():.2f} ms")
        print(f"Minimum response time: {times.min():.2f} ms")
        print(f"Maximum response time: {times.max():.2f} ms")
        print(f"Standard deviation: {times.std():.2f} ms")
    else:
        print("Response time: Not recorded")

    summary.append({
        "Method": method,
        "Total_Questions": total,
        "Correct": correct,
        "Partially_Correct": partial,
        "Incorrect": incorrect,
        "Accuracy_Percent": accuracy,
        "Failure_Rate_Percent": failure_rate,
        "Recorded_Response_Times": len(times),
        "Mean_Response_Time_ms": times.mean(),
        "Median_Response_Time_ms": times.median(),
        "Min_Response_Time_ms": times.min(),
        "Max_Response_Time_ms": times.max(),
        "Standard_Deviation_ms": times.std()
    })

summary_df = pd.DataFrame(summary)

df.to_csv(folder / "group_detailed_results.csv", index=False)
summary_df.to_csv(folder / "group_summary.csv", index=False)

print("\nAnalysis completed successfully.")
print("Detailed results saved to group_detailed_results.csv")
print("Summary saved to group_summary.csv")
