
import pandas as pd
import os

def clean_data(filename):

    # Step 1: Read CSV or Excel file
    if filename.endswith(".csv"):
        df = pd.read_csv(filename, skipinitialspace=True)

    elif filename.endswith(".xlsx"):
        df = pd.read_excel(filename)

    else:
        print("Unsupported file format")
        return

    # Step 2: Handle empty spaces as missing values
    df = df.replace(r"^\s*$", pd.NA, regex=True)

    print("ORIGINAL DATA")
    print(df)

    original_rows = len(df)

    # Step 3: Count missing values
    missing_before = df.isnull().sum().sum()

    # Step 4: Remove duplicate rows
    df = df.drop_duplicates()

    duplicates_removed = original_rows - len(df)

    # Step 5: Fill missing values
    for col in df.columns:

        if pd.api.types.is_numeric_dtype(df[col]):
            average = df[col].mean()
            df[col] = df[col].fillna(average)

        else:
            df[col] = df[col].fillna("Unknown")

    # Step 6: Save cleaned file
    output_file = "cleaned_" + os.path.basename(filename)

    if filename.endswith(".csv"):
        df.to_csv(output_file, index=False)

    else:
        df.to_excel(output_file, index=False)

    # Step 7: Generate cleaning report
    report = f"""
DATA CLEANING REPORT

Input file: {filename}
Output file: {output_file}

Original rows: {original_rows}
Final rows: {len(df)}
Duplicates removed: {duplicates_removed}
Missing values before cleaning: {missing_before}
Missing values after cleaning: {df.isnull().sum().sum()}

Cleaning completed successfully!
"""

    with open("cleaning_report.txt", "w") as file:
        file.write(report)

    # Step 8: Display results
    print("\nCLEANED DATA")
    print(df)

    print(report)


# Run the program
clean_data("employees.csv")
