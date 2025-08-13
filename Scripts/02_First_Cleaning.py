import pandas as pd
import numpy as np
import sqlite3

# -------------------------
# File paths configuration
CSV_INPUT_PATH = r'C:\Users\josem\Desktop\Proyecto GItHub\DATA_ENOE\Data_csv\ENOE_JOIN.csv'
DB_PATH = r"C:\Users\josem\Desktop\Proyecto GItHub\DATA_ENOE\enoe_2025_trim1.db"
CSV_EXPORT_PATH = "clean_enoe_data.csv"

# -------------------------
def read_and_clean_data(csv_path):
    """Read CSV, drop missing values, convert and filter columns."""
    df = pd.read_csv(csv_path, encoding="utf-8")

    # Drop rows with missing values in critical columns
    df.dropna(subset=[
        "gender", "age", "education_level_code", "state_code", "zone_type",
        "monthly_income", "weekly_hours"
    ], inplace=True)

    # Convert columns to numeric (coerce errors to NaN)
    cols_to_numeric = ["gender", "age", "monthly_income", "weekly_hours", "income_per_hour", "zone_type"]
    for col in cols_to_numeric:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Filter data based on logical ranges
    df = df[
        (df["age"].between(15, 65)) &
        (df["monthly_income"] > 0) & (df["monthly_income"] < 150000) &
        (df["weekly_hours"] >= 10) & (df["weekly_hours"] <= 84)
    ]

    return df

# -------------------------
def map_labels_and_transform(df):
    """Map coded values to readable labels and compute derived columns."""

    # Gender mapping
    df["gender"] = df["gender"].map({1: "Male", 2: "Female"})

    # Zone mapping
    df["zone"] = df["zone_type"].map({1: "Urban", 2: "Rural"})

    # State mapping
    state_names = {
        1: "Aguascalientes", 2: "Baja California", 3: "Baja California Sur", 4: "Campeche",
        5: "Coahuila", 6: "Colima", 7: "Chiapas", 8: "Chihuahua", 9: "Mexico City", 10: "Durango",
        11: "Guanajuato", 12: "Guerrero", 13: "Hidalgo", 14: "Jalisco", 15: "Estado de México",
        16: "Michoacán", 17: "Morelos", 18: "Nayarit", 19: "Nuevo León", 20: "Oaxaca",
        21: "Puebla", 22: "Querétaro", 23: "Quintana Roo", 24: "San Luis Potosí", 25: "Sinaloa",
        26: "Sonora", 27: "Tabasco", 28: "Tamaulipas", 29: "Tlaxcala", 30: "Veracruz",
        31: "Yucatán", 32: "Zacatecas"
    }
    df["state"] = df["state_code"].map(state_names)

    # Compute income per hour if missing
    def compute_income_per_hour(row):
        if pd.isna(row["income_per_hour"]):
            if pd.notnull(row["monthly_income"]) and pd.notnull(row["weekly_hours"]) and row["weekly_hours"] > 0:
                return round(row["monthly_income"] / (row["weekly_hours"] * 4.3), 2)
        return row["income_per_hour"]

    df["income_per_hour"] = df.apply(compute_income_per_hour, axis=1)

    # Group education levels
    def education_group(level):
        if pd.isna(level):
            return "Unspecified"
        elif level == 1:
            return "Incomplete Elementary School"
        elif level == 2:
            return "Complete Elementary School"
        elif level == 3:
            return "Complete Middle School"
        elif level == 4:
            return "Upper Middle School or Higher"
        elif level == 5:
            return "Unspecified"
        else:
            return "Other"

    df["education_level"] = df["education_level_code"].apply(education_group)

    education_years_equivalence = {
        "Incomplete Elementary School": 2,
        "Complete Elementary School": 6,
        "Complete Middle School": 9,
        "Upper Middle School or Higher": 15,
        "Unspecified": np.nan,
        "Other": np.nan
    }
    df["grouped_education_years"] = df["education_level"].map(education_years_equivalence)

    # Economic sector mapping
    sector_map = {
        1: "Agriculture, livestock, forestry, hunting and fishing",
        2: "Extractive industry and electricity",
        3: "Manufacturing industry",
        4: "Construction",
        5: "Commerce",
        6: "Restaurants and accommodation services",
        7: "Transport, communications, postal and storage services",
        8: "Professional, financial and corporate services",
        9: "Social services",
        10: "Other services",
        11: "Government and international organizations",
        0: "Unspecified"
    }
    df["economic_sector"] = df["job_sector"].map(sector_map)

    # Medical care mapping
    medical_care_map = {
        1: "IMSS",
        2: "ISSSTE",
        3: "Other institution",
        4: "No health coverage",
        5: "Unspecified"
    }
    df["job_medical_care"] = df["medical_care"].map(medical_care_map)

    # Job formality classification
    def classify_formality(x):
        if x in [1, 2, 3]:
            return "Formal"
        elif x == 4:
            return "Informal"
        elif x == 5:
            return "Unspecified"
        else:
            return None

    df["job_formality"] = df["medical_care"].apply(classify_formality)

    # Occupational position mapping
    pos_ocu_map = {
        1: "Employee",
        2: "Employer",
        3: "Self-employed",
        4: "Unpaid worker",
        5: "Unspecified",
        0: "Unspecified"
    }
    df["occupational_position"] = df["job_type"].map(pos_ocu_map)

    return df

# -------------------------
def select_columns_for_analysis(df):
    """Select relevant columns for analysis."""
    columns = [
        "gender", "age", "education_level", "grouped_education_years", "state", "zone",
        "economic_sector", "job_medical_care", "job_formality", "occupational_position",
        "monthly_income", "weekly_hours", "income_per_hour"
    ]
    return df[columns]

# -------------------------
def save_to_sqlite(df, db_path):
    """Save DataFrame to SQLite database."""
    conn = sqlite3.connect(db_path)
    df.to_sql("ENOE_DATA", conn, if_exists="replace", index=False)
    conn.close()

# -------------------------
def export_to_csv(df, csv_path):
    """Export DataFrame to CSV file."""
    df.to_csv(csv_path, index=False)

# -------------------------
def main():
    df = read_and_clean_data(CSV_INPUT_PATH)
    df = map_labels_and_transform(df)
    df_clean = select_columns_for_analysis(df)
    save_to_sqlite(df_clean, DB_PATH)
    export_to_csv(df_clean, CSV_EXPORT_PATH)

    print(df_clean.info())
    print(df_clean.describe())
    print("Data cleaned successfully. Sample:")
    print(df_clean.head())

if __name__ == "__main__":
    main()
