import sqlite3
import pandas as pd

# -------------------------
# File paths configuration
DB_PATH = r"C:\Users\josem\Desktop\Proyecto GItHub\DATA_ENOE\enoe_2025_trim1.db"
CSV_SDEM_PATH = r"C:\Users\josem\Desktop\Proyecto GItHub\DATA_ENOE\Data_csv\ENOE_SDEMT125.csv"
CSV_COE2_PATH = r"C:\Users\josem\Desktop\Proyecto GItHub\DATA_ENOE\Data_csv\ENOE_COE2T125.csv"
EXPORT_CSV_PATH = r"C:\Users\josem\Desktop\Proyecto GItHub\DATA_ENOE\enoe_data.csv"

# -------------------------
def read_csv_files():
    """Reads SDEM and COE2 CSV files."""
    sdem = pd.read_csv(CSV_SDEM_PATH, encoding="latin1", low_memory=False)
    coe2 = pd.read_csv(CSV_COE2_PATH, encoding="latin1", low_memory=False)
    return sdem, coe2

# -------------------------
def analyze_age_discrepancies(df_sdem, df_coe2):
    """Merge data and analyze discrepancies in age columns."""
    merged = df_sdem.merge(
        df_coe2,
        on=['ent', 'con', 'upm', 'v_sel', 'n_pro_viv', 'n_hog', 'n_ren', 'd_sem'],
        how='left',
        suffixes=('_sdem', '_coe2')
    )

    # Convert age columns to numeric, coercing errors to NaN
    merged['eda_sdem'] = pd.to_numeric(merged['eda_sdem'], errors='coerce')
    merged['eda_coe2'] = pd.to_numeric(merged['eda_coe2'], errors='coerce')

    # Identify rows where age differs and age_coe2 is not null
    cross_terms = merged[
        merged['eda_coe2'].notna() &
        (merged['eda_sdem'] != merged['eda_coe2'])
    ]

    # Calculate differences
    merged['age_difference'] = merged['eda_sdem'] - merged['eda_coe2']
    merged['abs_diff'] = merged['age_difference'].abs()

    print(f"Number of records with differing age values: {len(cross_terms)}")

    acceptable = merged[merged['abs_diff'] <= 1]
    total_with_eda_coe2 = len(merged[merged['eda_coe2'].notna()])
    print(f"Acceptable age matches within ±1 year: {len(acceptable)} of {total_with_eda_coe2}")

# -------------------------
def create_and_populate_sqlite(df_sdem, df_coe2):
    """Creates SQLite database and inserts CSV data as tables."""
    conn = sqlite3.connect(DB_PATH)

    # Convert age columns to numeric with coercion
    df_sdem['eda'] = pd.to_numeric(df_sdem['eda'], errors='coerce')
    df_coe2['eda'] = pd.to_numeric(df_coe2['eda'], errors='coerce')

    # Insert tables into SQLite database (replace if exists)
    df_sdem.to_sql("SDEM", conn, if_exists="replace", index=False)
    df_coe2.to_sql("COE2", conn, if_exists="replace", index=False)

    # Verify tables
    tables = conn.execute("SELECT name FROM sqlite_master WHERE type='table';").fetchall()
    print("Created tables in SQLite database:", tables)

    return conn

# -------------------------
def perform_join_and_export(conn):
    """Perform SQL join on SQLite tables and export result as CSV."""
    query = """
    SELECT 
        s.sex AS gender,
        s.eda AS age,
        s.niv_ins AS education_level_code,
        s.ent AS state_code,
        s.ur AS zone_type,
        s.rama_est2 AS job_sector,
        s.imssissste AS medical_care,
        s.pos_ocu AS job_type,
        s.ingocup AS monthly_income,
        s.hrsocup AS weekly_hours,
        ROUND(s.ing_x_hrs, 2) AS income_per_hour
    FROM SDEM s
    LEFT JOIN COE2 c
      ON s.ent = c.ent
     AND s.con = c.con
     AND s.upm = c.upm
     AND s.v_sel = c.v_sel
     AND s.n_pro_viv = c.n_pro_viv
     AND s.n_hog = c.n_hog
     AND s.n_ren = c.n_ren
     AND s.d_sem = c.d_sem
    """

    df_joined = pd.read_sql_query(query, conn)

    # Insert the joined dataframe back into SQLite (optional)
    df_joined.to_sql("ENEO_JOIN", conn, if_exists="replace", index=False)

    # Close connection
    conn.close()

    # Export joined data to CSV
    df_joined.to_csv(EXPORT_CSV_PATH, index=False)
    print(f"Export completed: {EXPORT_CSV_PATH}")

# -------------------------
def main():
    # Step 1: Read CSV files
    df_sdem, df_coe2 = read_csv_files()

    # Step 2: Analyze age discrepancies
    analyze_age_discrepancies(df_sdem, df_coe2)

    # Step 3: Create and populate SQLite database
    conn = create_and_populate_sqlite(df_sdem, df_coe2)

    # Step 4: Perform join and export results
    perform_join_and_export(conn)

if __name__ == "__main__":
    main()




