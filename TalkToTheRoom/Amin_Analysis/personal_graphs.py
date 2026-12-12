import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

folder = Path(__file__).resolve().parent
graphs = folder / "graphs"
graphs.mkdir(exist_ok=True)

df = pd.read_excel(folder / "Amin_Experimental_Results.xlsx")
df.columns = df.columns.str.strip().str.upper()
df["RESULT"] = df["RESULT"].str.strip().str.upper()

passed = (df["RESULT"] == "PASS").sum()
failed = (df["RESULT"] == "FAIL").sum()

plt.figure(figsize=(8, 6))
plt.bar(["Passed", "Failed"], [passed, failed],
        color=["seagreen", "indianred"])
plt.title("Personal Geometry Test Results")
plt.ylabel("Number of Questions")
plt.ylim(0, len(df))
plt.tight_layout()
plt.savefig(graphs / "personal_accuracy.png", dpi=300)
plt.close()

plt.figure(figsize=(10, 6))
plt.bar(df["TEST ID"], df["RESPONSE TIME (MS)"],
        color="steelblue")
plt.axhline(df["RESPONSE TIME (MS)"].mean(),
            color="red", linestyle="--",
            label="Mean response time")
plt.title("Geometry Response Time by Question")
plt.xlabel("Test ID")
plt.ylabel("Response Time (ms)")
plt.legend()
plt.tight_layout()
plt.savefig(graphs / "personal_response_times.png", dpi=300)
plt.close()

plt.figure(figsize=(8, 6))
plt.pie([passed, failed],
        labels=["Passed", "Failed"],
        autopct="%1.1f%%",
        colors=["seagreen", "indianred"],
        startangle=90)
plt.title("Personal Geometry Accuracy Distribution")
plt.tight_layout()
plt.savefig(graphs / "personal_accuracy_distribution.png", dpi=300)
plt.close()

print("All three graphs generated successfully.")
print(f"Graphs saved in: {graphs}")