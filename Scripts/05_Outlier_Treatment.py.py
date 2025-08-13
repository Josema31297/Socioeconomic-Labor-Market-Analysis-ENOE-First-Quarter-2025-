import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# -------------------------
# Load dataset
df = pd.read_csv(r'C:\Users\josem\Desktop\Proyecto GItHub\DATA_ENOE\Data_csv\ENOE_Clean2.csv', encoding="utf-8")

# -------------------------
# Minimum realistic values based on prior analysis
min_values = {
    "income_per_hour": 10.0,
    "monthly_income": 1000.0,
    "weekly_hours": 10.0  
}

# -------------------------
def detect_outliers_iqr(df, variables, k=1.5):
    """
    Detect outliers using the IQR method with a custom lower limit truncation.
    
    Parameters:
        df (DataFrame): Input dataframe.
        variables (list): List of variable names to analyze.
        k (float): Multiplier for the IQR range (default 1.5).
    
    Returns:
        DataFrame: Summary with IQR statistics and number of outliers.
    """
    results = []

    for var in variables:
        Q1 = df[var].quantile(0.25)
        Q3 = df[var].quantile(0.75)
        IQR = Q3 - Q1

        # Calculate upper bound for outliers
        upper_limit = Q3 + k * IQR

        # Calculate lower bound but truncate at minimum realistic value
        lower_limit = max(Q1 - k * IQR, min_values[var])

        # Identify outliers outside these bounds
        outliers = df[(df[var] < lower_limit) | (df[var] > upper_limit)]
        amount = len(outliers)

        results.append({
            "variable": var,
            "Q1": round(Q1, 2),
            "Q3": round(Q3, 2),
            "IQR": round(IQR, 2),
            "Lower limit": round(lower_limit, 2),
            "Upper limit": round(upper_limit, 2),
            "Number of outliers": amount
        })

    return pd.DataFrame(results)

# Variables to analyze
variables = ["income_per_hour", "monthly_income", "weekly_hours"]

# Detect and summarize outliers
summary_outliers = detect_outliers_iqr(df, variables)
print(summary_outliers)

# -------------------------
# Outlier treatment with realistic limits

# Create a copy of the dataframe for cleaning
df_cleaned = df.copy()

# Define realistic min and max limits for winsorization/truncation
limits = {
    "income_per_hour": {"min": 10.0, "max": 129.8},
    "monthly_income": {"min": 1000.0, "max": 22575.0},
    "weekly_hours": {"min": 16.5, "max": 68.5}
}

# Calculate Q1, Q3, IQR and IQR lower limit for each variable
quantiles = {}
for var in limits.keys():
    Q1 = df[var].quantile(0.25)
    Q3 = df[var].quantile(0.75)
    IQR = Q3 - Q1
    quantiles[var] = {
        "Q1": Q1,
        "Q3": Q3,
        "IQR": IQR,
        "iqr_lower_limit": Q1 - 1.5 * IQR
    }

# Identify and flag lower outliers that are below IQR limit but above realistic minimum
for var in limits.keys():
    real_min = limits[var]["min"]
    iqr_lower = quantiles[var]["iqr_lower_limit"]

    df[f"{var}_lower_outlier"] = df[var].apply(lambda x: real_min <= x < iqr_lower)

# Remove rows with values below minimum realistic limits
for var, lim in limits.items():
    df_cleaned = df_cleaned[df_cleaned[var] >= lim["min"]]

# Winsorize upper extreme values by clipping at defined max limits
for var, lim in limits.items():
    df_cleaned[var] = df_cleaned[var].clip(upper=lim["max"])

# -------------------------
# Display descriptive statistics before and after cleaning
print("Before cleaning (original data):")
print(df[variables].describe())

print("\nAfter cleaning (outliers treated):")
print(df_cleaned[variables].describe())

# -------------------------
# Visualize boxplots before and after cleaning for comparison
fig, axs = plt.subplots(3, 2, figsize=(12, 12))

for i, var in enumerate(variables):
    sns.boxplot(x=df[var], ax=axs[i, 0], color="salmon")
    axs[i, 0].set_title(f"{var} - Before Cleaning")
    
    sns.boxplot(x=df_cleaned[var], ax=axs[i, 1], color="lightgreen")
    axs[i, 1].set_title(f"{var} - After Cleaning")

plt.tight_layout()
plt.show()

# -------------------------
# Save the cleaned dataframe to CSV
df_cleaned.to_csv("ENOE_Clean3.csv", index=False)
print("Cleaned data saved to ENOE_Clean3.csv")
