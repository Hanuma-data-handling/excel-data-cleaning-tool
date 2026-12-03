
import pandas as pd

data = {
    "name": ["Ram", "Sita", "John", "Ram", "Priya"],
    "age": [25, None, 30, 25, 22],
    "city": ["Delhi", "Mumbai", None, "Delhi", "Hyderabad"],
    "salary": [30000, 40000, None, 30000, 35000]
}

df = pd.DataFrame(data)

df.to_csv("employees.csv", index=False)

def clean_data(filename):

    df = pd.read_csv(filename)

    print("Original Data:")
    print(df)

    original_rows = len(df)

    df = df.drop_duplicates()

    duplicates_removed = original_rows - len(df)

    for col in df.columns:
        if pd.api.types.is_numeric_dtype(df[col]):
            df[col] = df[col].fillna(df[col].mean())
        else:
            df[col] = df[col].fillna("Unknown")

    df.to_csv("cleaned_employees.csv", index=False)

    print("\nCleaning Report")
    print("Original rows:", original_rows)
    print("Final rows:", len(df))
    print("Duplicates removed:", duplicates_removed)
    print("Cleaned file saved successfully!")

    print("\nCleaned Data:")
    print(df)

clean_data("employees.csv")
