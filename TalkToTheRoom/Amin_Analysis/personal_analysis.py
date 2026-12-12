
import pandas as pd
from pathlib import Path

folder = Path(__file__).resolve().parent
df = pd.read_excel(folder / "Amin_Experimental_Results.xlsx")

df.columns = df.columns.str.strip().str.upper()
df["RESULT"] = df["RESULT"].str.strip().str.upper()

total = len(df)
passed = (df["RESULT"] == "PASS").sum()
failed = (df["RESULT"] == "FAIL").sum()

accuracy = (passed / total) * 100

response_times = df["RESPONSE TIME (MS)"]

print("PERSONAL GEOMETRY EXPERIMENT")
print("----------------------------")
print(f"Total tests: {total}")
print(f"Passed tests: {passed}")
print(f"Failed tests: {failed}")
print(f"Accuracy: {accuracy:.2f}%")
print(f"Failure rate: {failed / total * 100:.2f}%")
print(f"Average response time: {response_times.mean():.2f} ms")
print(f"Median response time: {response_times.median():.2f} ms")
print(f"Minimum response time: {response_times.min():.2f} ms")
print(f"Maximum response time: {response_times.max():.2f} ms")
print(f"Standard deviation: {response_times.std():.2f} ms")
