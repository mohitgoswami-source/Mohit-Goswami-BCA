import pandas as pd

# Sample student dataset
data = {
    "Name": ["Rohan", "Deva", "Licky", "Priya", "Mohit"],
    "Age": [20, 21, None, 20, 22],
    "Height": [170, None, 165, 160, 172],
    "Weight": [65, 70, 55, None, 68],
    "Grade": ["A", "B", "A", "B", None]
}

df = pd.DataFrame(data)

print("Original Dataset:")
print(df)

# Fill missing numerical values with mean
df["Age"] = df["Age"].fillna(df["Age"].mean())
df["Height"] = df["Height"].fillna(df["Height"].mean())
df["Weight"] = df["Weight"].fillna(df["Weight"].mean())

# Fill missing categorical value with mode
df["Grade"] = df["Grade"].fillna(df["Grade"].mode()[0])

print("\nDataset After Handling Missing Values:")
print(df)