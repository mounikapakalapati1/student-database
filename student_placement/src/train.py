import pandas as pd

# Read dataset
df = pd.read_csv("C:\Users\HP\Downloads\student_placement_prediction_dataset_2026-selected-columns.csv")

# Display first 5 rows
print(df.head())

# Display shape
print("Rows and Columns:", df.shape)

# Display information
print(df.info())

# Display statistics
print(df.describe())