import pandas as pd
from src.data_loader import inspect_dataset

test_data = {
    "Name": ["Alice", "Bob", "Charlie", "David", "Eve"],
    "Age": [25, None, 35, 40, 45],
    "Study_hours": [5, 10, 15, 20, None],
}

test_data2 = {
    "Name": ["Alice", "Bob", "Charlie", "David", "Eve"],
    "Age": [25, 30, 35, 40, 45],
    "Study_hours": [5, 10, 15, 20, 25],
}

test_data3 = {
    "Name": ["Alice", "Bob", "Charlie", "David", "Alice"],
    "Age": [25, 30, 35, 40, 25],
    "Study_hours": [5, 10, 15, 20, 5],
}

df_missing = pd.DataFrame(test_data)
df_complete = pd.DataFrame(test_data2)
df_duplicates = pd.DataFrame(test_data3)

print("Test DataFrame:")

print("\n---Inspection Results---")
results1 = inspect_dataset(df_missing)
results2 = inspect_dataset(df_complete)
results3 = inspect_dataset(df_duplicates)

assert results1["quality"]["total_missing_values"] == 2
assert results1["quality"]["duplicate_rows"] == 0

assert results2["quality"]["total_missing_values"] == 0
assert results2["quality"]["duplicate_rows"] == 0

assert results3["quality"]["total_missing_values"] == 0
assert results3["quality"]["duplicate_rows"] == 1
