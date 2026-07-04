import pandas as pd

# Read CSV file
df = pd.read_csv("student_data.csv")

# Calculate Total Marks
df["Total"] = df[["Maths", "Python", "DBMS", "Statistics"]].sum(axis=1)

# Calculate Percentage
df["Percentage"] = df["Total"] / 4

# Assign Grade
def grade(percent):
    if percent >= 90:
        return "A"
    elif percent >= 75:
        return "B"
    elif percent >= 60:
        return "C"
    else:
        return "D"

df["Grade"] = df["Percentage"].apply(grade)

# Pass / Fail
df["Result"] = df["Percentage"].apply(
    lambda x: "Pass" if x >= 40 else "Fail"
)

print("Student Performance Report")
print(df)
# Find Topper
topper = df.loc[df["Percentage"].idxmax()]

print("\nTopper Details")
print("Name:", topper["Name"])
print("Percentage:", topper["Percentage"])

# Class Average
average_percentage = df["Percentage"].mean()

print("\nClass Average Percentage:")
print(round(average_percentage, 2))
import matplotlib.pyplot as plt

# Create Bar Chart
plt.figure(figsize=(8,5))

plt.bar(df["Name"], df["Percentage"])

plt.title("Student Performance Analysis")
plt.xlabel("Student Name")
plt.ylabel("Percentage")

plt.show()
# Export report to Excel
df.to_excel("performance_report.xlsx", index=False)

print("\nExcel report generated successfully!")