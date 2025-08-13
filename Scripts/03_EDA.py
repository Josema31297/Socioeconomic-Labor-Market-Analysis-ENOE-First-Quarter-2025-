import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

# -------------------------
def load_data(path):
    """Load dataset from CSV file."""
    df = pd.read_csv(path, encoding="utf-8")
    print("Initial data preview:")
    print(df.head())
    print("\nData description:")
    print(df.describe())
    return df

# -------------------------
def plot_income_distribution(df):
    """Plot histogram of income per hour."""
    plt.figure(figsize=(10, 5))
    sns.histplot(df["income_per_hour"], bins=50, kde=True, color='skyblue')
    plt.title("Distribution of Income Per Hour")
    plt.xlabel("Income per hour (MXN)")
    plt.ylabel("Frequency")
    plt.grid(True)
    plt.tight_layout()
    plt.show()

# -------------------------
def plot_income_by_gender(df):
    """Plot boxplot of income per hour by gender."""
    plt.figure(figsize=(8, 5))
    sns.boxplot(x="gender", y="income_per_hour", data=df, palette="pastel")
    plt.title("Income Per Hour by Gender")
    plt.ylabel("Income per hour (MXN)")
    plt.xlabel("Gender")
    plt.grid(True)
    plt.tight_layout()
    plt.show()

# -------------------------
def plot_avg_income_by_education(df):
    """Plot average income per hour by education level."""
    edu_income = df.groupby("education_level")["income_per_hour"].mean().reset_index()
    plt.figure(figsize=(10, 6))
    sns.barplot(x="education_level", y="income_per_hour", data=edu_income, palette="viridis")
    plt.title("Average Income Per Hour by Education Level")
    plt.xlabel("Education Level")
    plt.ylabel("Income per hour (MXN)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

# -------------------------
def plot_avg_income_by_state(df):
    """Plot average income per hour by state."""
    income_by_state = df.groupby("state")["income_per_hour"].mean().sort_values(ascending=False)
    plt.figure(figsize=(12, 7))
    sns.barplot(x=income_by_state.values, y=income_by_state.index, palette="viridis")
    plt.title("Average Income Per Hour by State")
    plt.xlabel("Income per hour (MXN)")
    plt.ylabel("State")
    plt.grid(True, axis='x', linestyle='--', alpha=0.5)
    plt.tight_layout()
    plt.show()

# -------------------------
def plot_age_distribution(df):
    """Plot histogram of age."""
    plt.figure(figsize=(8, 5))
    df["age"].hist(bins=20, color="skyblue", edgecolor="black")
    plt.title("Age Distribution")
    plt.xlabel("Age")
    plt.ylabel("Frequency")
    plt.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    plt.show()

# -------------------------
def plot_education_frequency(df):
    """Plot frequency count of education levels."""
    df["education_level"].value_counts().sort_values().plot(
        kind="barh", color="mediumseagreen", edgecolor="black", figsize=(8, 5)
    )
    plt.title("Frequency by Education Level")
    plt.xlabel("Number of People")
    plt.ylabel("Education Level")
    plt.grid(axis="x", alpha=0.3)
    plt.tight_layout()
    plt.show()

# -------------------------
def plot_gender_distribution(df):
    """Plot pie chart of gender distribution."""
    df["gender"].value_counts().plot(
        kind="pie", autopct="%1.1f%%", startangle=90, colors=["cornflowerblue", "lightpink"]
    )
    plt.title("Gender Distribution")
    plt.ylabel("")
    plt.tight_layout()
    plt.show()

# -------------------------
def plot_income_by_zone(df):
    """Plot boxplot of income per hour by zone type."""
    plt.figure(figsize=(6, 5))
    sns.boxplot(x="zone", y="income_per_hour", data=df, palette="pastel")
    plt.title("Income Per Hour by Zone Type")
    plt.xlabel("Zone")
    plt.ylabel("Income per hour (MXN)")
    plt.tight_layout()
    plt.show()

# -------------------------
def plot_correlation_heatmap(df):
    """Plot heatmap of correlations between numeric variables."""
    plt.figure(figsize=(8, 6))
    sns.heatmap(
        df[["age", "monthly_income", "weekly_hours", "income_per_hour", "grouped_education_years"]].corr(),
        annot=True, cmap="coolwarm", fmt=".2f"
    )
    plt.title("Correlation Between Numeric Variables")
    plt.tight_layout()
    plt.show()

# -------------------------
def plot_income_by_sector(df):
    """Plot average income per hour by economic sector."""
    sector_income = df.groupby("economic_sector")["income_per_hour"].mean().sort_values()
    sector_income.plot(kind="barh", color="teal", figsize=(10, 6))
    plt.title("Average Income Per Hour by Economic Sector")
    plt.xlabel("Income per hour (MXN)")
    plt.ylabel("Economic Sector")
    plt.grid(axis="x", linestyle="--", alpha=0.5)
    plt.tight_layout()
    plt.show()

# -------------------------
def plot_income_by_job_formality(df):
    """Plot boxplot of income per hour by job formality."""
    plt.figure(figsize=(8, 5))
    sns.boxplot(x="job_formality", y="income_per_hour", data=df, palette="Set2")
    plt.title("Income Per Hour by Job Formality")
    plt.xlabel("Formality")
    plt.ylabel("Income per hour (MXN)")
    plt.tight_layout()
    plt.show()

# -------------------------
def plot_income_by_occupational_position(df):
    """Plot boxplot of income per hour by occupational position."""
    plt.figure(figsize=(10, 6))
    sns.boxplot(data=df, x="occupational_position", y="income_per_hour", palette="Set3")
    plt.title("Income Per Hour by Occupational Position")
    plt.xlabel("Occupational Position")
    plt.ylabel("Income per hour (MXN)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

# -------------------------
def plot_age_vs_income_scatter(df):
    """Plot scatterplot of age vs income per hour, colored by gender."""
    plt.figure(figsize=(10, 6))
    sns.scatterplot(data=df, x="age", y="income_per_hour", hue="gender", alpha=0.5)
    plt.title("Relation Between Age and Income Per Hour")
    plt.xlabel("Age")
    plt.ylabel("Income per hour (MXN)")
    plt.grid(True)
    plt.tight_layout()
    plt.show()

# -------------------------
def identify_high_income_cases(df, threshold=500):
    """Print cases with income per hour above a high threshold."""
    anomalies = df[df["income_per_hour"] > threshold]
    print(f"Cases with anomalously high income per hour (>{threshold} MXN):")
    print(anomalies[["age", "gender", "income_per_hour", "monthly_income", "weekly_hours"]])

# -------------------------
def identify_top_outliers(df, quantile=0.99):
    """Print top outliers in income per hour based on quantile threshold."""
    q_value = df["income_per_hour"].quantile(quantile)
    outliers = df[df["income_per_hour"] > q_value]
    print(f"Number of records in top {int((1-quantile)*100)}% of income: {len(outliers)}")
    print(outliers[["age", "gender", "education_level", "income_per_hour"]].head(10))

# -------------------------
def main():
    # Load data
    df = load_data(r'C:\Users\josem\Desktop\Proyecto GItHub\DATA_ENOE\Data_csv\ENOE_Data.csv')

    # Plot distributions and summaries
    plot_income_distribution(df)
    plot_income_by_gender(df)
    plot_avg_income_by_education(df)
    plot_avg_income_by_state(df)
    plot_age_distribution(df)
    plot_education_frequency(df)
    plot_gender_distribution(df)
    plot_income_by_zone(df)
    plot_correlation_heatmap(df)
    plot_income_by_sector(df)
    plot_income_by_job_formality(df)
    plot_income_by_occupational_position(df)
    plot_age_vs_income_scatter(df)

    # Identify anomalies and outliers
    identify_high_income_cases(df)
    identify_top_outliers(df)

if __name__ == "__main__":
    main()

