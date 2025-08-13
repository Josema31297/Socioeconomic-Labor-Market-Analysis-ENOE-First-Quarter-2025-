import pandas as pd
import numpy as np

# -------------------------
def load_data(path):
    """Load dataset from CSV file."""
    df = pd.read_csv(path, encoding="utf-8")
    return df

# -------------------------
def count_ambiguous_terms(df):
    """Count the number of 'Unspecified' terms in key columns."""
    edu_unspecified = df[df["education_level"].str.lower() == "unspecified"].shape[0]
    formality_unspecified = df[df["job_formality"].str.lower() == "unspecified"].shape[0]
    sector_unspecified = df[df["economic_sector"].str.lower() == "unspecified"].shape[0]
    return edu_unspecified, formality_unspecified, sector_unspecified

# -------------------------
def replace_education_unspecified(df):
    """Replace 'Unspecified' in education_level with 'Complete Middle School'."""
    df["education_level"] = df["education_level"].replace("Unspecified", "Complete Middle School")
    return df

# -------------------------
def drop_unspecified_rows(df):
    """Drop rows where job_formality or economic_sector are 'Unspecified'."""
    mask_valid_formality = df["job_formality"].str.lower() != "unspecified"
    mask_valid_sector = df["economic_sector"].str.lower() != "unspecified"
    df_cleaned = df[mask_valid_formality & mask_valid_sector].copy()
    return df_cleaned

# -------------------------
def map_grouped_education_years(df):
    """Map education_level to grouped education years."""
    education_years_equivalence = {
        "Incomplete Elementary School": 2,      
        "Complete Elementary School": 6,       
        "Complete Middle School": 9,            
        "Upper Middle School or Higher": 15,    
        "Unspecified": np.nan,
        "Other": np.nan
    }
    df["grouped_education_years"] = df["education_level"].map(education_years_equivalence)
    return df

# -------------------------
def print_cleaning_summary(df_before, df_after, edu_before, formality_before, sector_before):
    """Print summary of cleaning steps and record counts."""
    edu_after = df_after[df_after["education_level"] == "Complete Middle School"].shape[0]
    formality_after = df_after[df_after["job_formality"].str.lower() == "unspecified"].shape[0]
    sector_after = df_after[df_after["economic_sector"].str.lower() == "unspecified"].shape[0]

    summary = {
        "Replaced 'Unspecified' in education_level": edu_before,
        "Dropped rows with 'Unspecified' in job_formality": formality_before,
        "Dropped rows with 'Unspecified' in economic_sector": sector_before,
        "Final records kept": df_after.shape[0]
    }
    summary_df = pd.DataFrame.from_dict(summary, orient="index", columns=["Amount"])
    print(summary_df)

# -------------------------
def detect_income_inconsistencies(df, threshold=0.30):
    """Detect and remove rows with inconsistent income_per_hour values."""
    # Calculate expected income per hour
    df["expected_income_per_hour"] = df.apply(
        lambda row: row["monthly_income"] / (row["weekly_hours"] * 4.3)
        if pd.notnull(row["monthly_income"]) and pd.notnull(row["weekly_hours"]) and row["weekly_hours"] > 0
        else np.nan,
        axis=1
    )

    # Calculate relative error
    df["relative_error"] = np.where(
        df["expected_income_per_hour"].notnull(),
        np.abs(df["income_per_hour"] - df["expected_income_per_hour"]) / df["expected_income_per_hour"],
        np.nan
    )

    # Identify inconsistent rows
    df["inconsistent_income"] = df["relative_error"] > threshold

    num_to_drop = df["inconsistent_income"].sum()
    print(f"Number of inconsistent income_per_hour records: {num_to_drop}")

    # Show inconsistent rows
    inconsistent_rows = df[df["inconsistent_income"]][[
        "monthly_income", "weekly_hours", "income_per_hour",
        "expected_income_per_hour", "relative_error"
    ]]
    print("Inconsistent records:")
    print(inconsistent_rows)

    # Remove inconsistent rows and drop helper columns
    df_clean = df[~df["inconsistent_income"]].copy()
    df_clean.drop(columns=["expected_income_per_hour", "relative_error", "inconsistent_income"], inplace=True)

    return df_clean

# -------------------------
def main():
    # Load data
    df = load_data(r'C:\Users\josem\Desktop\Proyecto GItHub\DATA_ENOE\Data_csv\ENOE_DATA.csv')

    # Count ambiguous terms before cleaning
    edu_unspecified_before, formality_unspecified_before, sector_unspecified_before = count_ambiguous_terms(df)

    # Replace 'Unspecified' in education_level
    df = replace_education_unspecified(df)

    # Drop rows with 'Unspecified' in job_formality and economic_sector
    df_cleaned = drop_unspecified_rows(df)

    # Map grouped education years
    df_cleaned = map_grouped_education_years(df_cleaned)

    # Print cleaning summary
    print_cleaning_summary(df, df_cleaned, edu_unspecified_before, formality_unspecified_before, sector_unspecified_before)

    # Detect and remove inconsistent income_per_hour records
    df_final = detect_income_inconsistencies(df_cleaned)

    # Save cleaned data to CSV
    df_final.to_csv("ENOE_Clean2.csv", index=False)
    print("Cleaned data saved to ENOE_Clean2.csv")

if __name__ == "__main__":
    main()
