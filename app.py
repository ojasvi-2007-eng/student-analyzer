import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# --- 1. SETTING STYLE FOR GRAPHS ---
sns.set_theme(style="whitegrid")
plt.rcParams['figure.figsize'] = (10, 6)

# --- 2. LOAD DATA ---
print("===== STUDENT MARKS ANALYSER =====")
df = pd.read_csv("student.csv")
print(f"Total Students: {len(df)}")

subjects = ['Maths', 'Science', 'English', 'Hindi', 'Computer']

# --- 3. CALCULATION ---
# Total, Percentage, Grade, Result
df['Total'] = df[subjects].sum(axis=1)
df['Percentage'] = df['Total'] / 5

def get_grade(per):
    if per >= 90:
        return 'A+'
    elif per >= 80:
        return 'A'
    elif per >= 70:
        return 'B'
    elif per >= 60:
        return 'C'
    elif per >= 50:
        return 'D'
    else:
        return 'F'

df['Grade'] = df['Percentage'].apply(get_grade)

# Pass / Fail Logic: If any subject < 33, Fail
def get_result(row):
    for sub in subjects:
        if row[sub] < 33:
            return 'Fail'
    return 'Pass'

df['Result'] = df.apply(get_result, axis=1)

# --- 4. SHOW ANALYSIS IN TERMINAL ---
print("\n--- Full Result Table ---")
print(df[['Name', 'Total', 'Percentage', 'Grade', 'Result']].to_string(index=False))

# Topper & Lowest
topper = df.loc[df['Total'].idxmax()]
lowest = df.loc[df['Total'].idxmin()]
print(f"\nTopper: {topper['Name']} - {topper['Total']} marks ({topper['Percentage']:.1f}%)")
print(f"Lowest: {lowest['Name']} - {lowest['Total']} marks ({lowest['Percentage']:.1f}%)")

# Pass / Fail Count
print(f"\nTotal Pass: {(df['Result'] == 'Pass').sum()}")
print(f"Total Fail: {(df['Result'] == 'Fail').sum()}")

# Subject-wise Average
print("\n--- Subject-wise Average ---")
print(df[subjects].mean().round(1))

# Save final result to new file
df.to_csv("final_result.csv", index=False)
print("\nFinal result saved in final_result.csv")

# --- 5. GRAPH 1: Top 5 Students Bar Chart ---
top5 = df.sort_values('Total', ascending=False).head(5)
plt.figure()
plt.bar(top5['Name'], top5['Total'], color='skyblue', edgecolor='black')
plt.title("Top 5 Students - Total Marks")
plt.xlabel("Student Name")
plt.ylabel("Total Marks")
plt.xticks(rotation=20)
plt.tight_layout()
plt.show()

# --- 6. GRAPH 2: Subject Average Comparison ---
avg_marks = df[subjects].mean()
plt.figure()
sns.barplot(x=avg_marks.index, y=avg_marks.values, palette='viridis')
plt.title("Average Marks in Each Subject")
plt.ylabel("Average Marks")
plt.ylim(0, 100)
plt.show()

# --- 7. GRAPH 3: Heatmap - Who is Weak in Which Subject ---
plt.figure(figsize=(10, 8))
heatmap_data = df.set_index('Name')[subjects]
sns.heatmap(heatmap_data, annot=True, cmap="YlGnBu", fmt="d", linewidths=0.5)
plt.title("Student Marks Heatmap - Dark = Low Marks, Light = High Marks")
plt.tight_layout()
plt.show()

# --- 8. GRAPH 4: Maths Marks Distribution ---
plt.figure()
sns.histplot(df['Maths'], bins=5, kde=True, color='orange')
plt.title("Maths Marks Distribution - How Many Students Got How Many Marks")
plt.xlabel("Maths Marks")
plt.ylabel("Number of Students")
plt.show()