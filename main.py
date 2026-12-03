
import pandas as pd

def clean_data(filename):

    if filename.endswith(".csv"):
        df = pd.read_csv(filename)

    elif filename.endswith(".xlsx"):
        df = pd.read_excel(filename)

    else:
        print("Unsupported file format")
        return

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

    if filename.endswith(".csv"):
        output_file = "cleaned_" + filename
        df.to_csv(output_file, index=False)

    else:
        output_file = "cleaned_" + filename
        df.to_excel(output_file, index=False)

    print("\nCleaning Report")
    print("Original rows:", original_rows)
    print("Final rows:", len(df))
    print("Duplicates removed:", duplicates_removed)
    print("Saved file:", output_file)

    print("\nCleaned Data:")
    print(df)


clean_data("employees.csv")
