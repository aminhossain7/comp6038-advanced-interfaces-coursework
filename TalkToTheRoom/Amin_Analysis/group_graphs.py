
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

folder = Path(__file__).resolve().parent
graphs = folder / "graphs"
graphs.mkdir(exist_ok=True)

summary = pd.read_csv(folder / "group_summary.csv")
details = pd.read_csv(folder / "group_detailed_results.csv")

summary["Method"] = summary["Method"].map({
    "geometry": "Geometry",
    "deepseek": "DeepSeek"
})

details["Method"] = details["Method"].map({
    "geometry": "Geometry",
    "deepseek": "DeepSeek"
})

colours = ["#4472C4", "#70AD47"]

plt.figure(figsize=(8, 6))

bars = plt.bar(
    summary["Method"],
    summary["Accuracy_Percent"],
    color=colours
)

plt.bar_label(bars, fmt="%.1f%%", padding=3)
plt.title("Room2: Geometry vs DeepSeek Accuracy")
plt.ylabel("Accuracy (%)")
plt.ylim(0, 100)
plt.grid(axis="y", alpha=0.25)
plt.tight_layout()

plt.savefig(
    graphs / "group_accuracy_comparison.png",
    dpi=300
)
plt.close()

distribution = summary.set_index("Method")[
    ["Correct", "Partially_Correct", "Incorrect"]
]

distribution.plot(
    kind="bar",
    figsize=(9, 6),
    color=["#70AD47", "#FFC000", "#C00000"],
    rot=0
)

plt.title("Room2: Answer Classification by Method")
plt.ylabel("Number of Questions")
plt.xlabel("Method")
plt.legend(["Correct", "Partially Correct", "Incorrect"])
plt.grid(axis="y", alpha=0.25)
plt.tight_layout()

plt.savefig(
    graphs / "group_answer_distribution.png",
    dpi=300
)
plt.close()

details["Correct"] = (
    details["Grade"].str.lower() == "correct"
).astype(int)

category_accuracy = details.groupby(
    ["Question_Type", "Method"]
)["Correct"].mean().unstack() * 100

category_accuracy = category_accuracy.reindex(
    columns=["Geometry", "DeepSeek"]
)

category_accuracy.plot(
    kind="bar",
    figsize=(12, 7),
    color=colours
)

plt.title("Room2: Accuracy by Question Category")
plt.ylabel("Accuracy (%)")
plt.xlabel("Question Category")
plt.ylim(0, 110)
plt.xticks(rotation=30, ha="right")
plt.grid(axis="y", alpha=0.25)
plt.tight_layout()

plt.savefig(
    graphs / "group_category_accuracy.png",
    dpi=300
)
plt.close()

deepseek = details[
    details["Method"] == "DeepSeek"
].dropna(subset=["Response_Time_ms"])

average = deepseek["Response_Time_ms"].mean()

plt.figure(figsize=(12, 6))

plt.plot(
    deepseek["Question_ID"],
    deepseek["Response_Time_ms"],
    marker="o",
    color="#4472C4",
    label="Response Time"
)

plt.axhline(
    average,
    color="red",
    linestyle="--",
    label=f"Mean: {average:.2f} ms"
)

plt.title("Room2: DeepSeek Response Time by Question")
plt.ylabel("Response Time (ms)")
plt.xlabel("Question ID")
plt.xticks(rotation=45)
plt.legend()
plt.grid(alpha=0.25)
plt.tight_layout()

plt.savefig(
    graphs / "group_deepseek_response_times.png",
    dpi=300
)
plt.close()

category_accuracy.to_csv(
    folder / "group_category_summary.csv"
)

print("All four group graphs generated successfully.")
print("Category accuracy summary saved.")
print(f"Graphs saved in: {graphs}")
