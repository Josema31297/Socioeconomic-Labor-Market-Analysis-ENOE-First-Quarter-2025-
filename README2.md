# Project Title: Socioeconomic Labor Market Analysis in Mexico Using ENOE Data of first quarter of 2025

## Project Description

This project aims to analyze the socioeconomic characteristics of the Mexican labor market using data from the National Survey of Occupation and Employment (ENOE). The goal is to identify key demographic and economic patterns, such as income distribution, education effects, job formality, and labor sector segmentation. The analysis combines data cleaning, exploratory data analysis, regression modeling, and unsupervised clustering techniques to provide insights into workforce profiles and income disparities.


## Repository Structure

The project repository is organized into distinct folders and scripts corresponding to each phase of the data analysis pipeline:

```plaintext
/project-root
│
├── data/                   # Raw and processed datasets (CSV files)
├── scripts/                # Python scripts for each analysis phase
│   ├── 01_extraction.py
│   ├── 02_first_cleaning.py
│   ├── 03_EDA.py
│   ├── 04_second_cleaning.py
│   ├── 05_outlier_treatment.py
│   ├── 06_multiple_linear_regression.py
│   └── 07_clustering.py
├── outputs/                # Generated outputs like cleaned data, models, and visualizations
│   ├── figures/            # Plots and charts organized by phase
│   ├── reports/            # Summaries and analysis reports
│   └── models/             # Saved model files
├── README.md               # Project documentation
└── requirements.txt        # List of required Python libraries
```
## Libraries and Tools

This project uses the following key libraries and tools for data extraction, cleaning, analysis, visualization, and modeling:

- **Python 3.8+** — Primary programming language.
- **pandas** — Data manipulation and analysis.
- **numpy** — Numerical computing.
- **matplotlib** — Data visualization.
- **seaborn** — Statistical data visualization built on top of matplotlib.
- **sqlite3** — Database management and SQL queries.
- **statsmodels** — Statistical modeling and regression analysis.
- **scikit-learn** — Machine learning utilities, including data preprocessing and clustering.
- **kmodes** — K-Prototypes clustering for mixed data types.
- **scipy** — Scientific computing (e.g., statistical tests, Box-Cox transformation).
- **jupyter** — Interactive notebooks for exploratory analysis and development.

---

### How to Install Required Packages

It is recommended to install the packages using `pip` with the provided `requirements.txt` file:

```bash
pip install -r requirements.txt
```
## Data Source

The primary dataset used in this project is from the **National Survey of Occupation and Employment (ENOE)** conducted by INEGI, Mexico’s official statistics institute.

### Dataset Details:

- **Name:** ENOE Trimester 1, 2025 (`ENOE_COE2T125` and `ENOE_SDEMT125` tables)
- **Description:** These tables contain detailed sociodemographic and labor information about Mexico’s working population.
- **Format:** CSV files extracted from the official database.

### Download Link:

The datasets can be downloaded directly from the INEGI website here:

[ENOE Trimester 1, 2025 Data Download (INEGI)](https://www.inegi.org.mx/programas/enoe/15ymas/)

Please download the files:

- `ENOE_COE2T125.csv`  
- `ENOE_SDEMT125.csv`

and place them in the `/data` folder before running the extraction scripts.

---

### Data Licensing and Usage

The ENOE data is publicly available and provided by INEGI under the open data license for non-commercial use. Please refer to the INEGI website for full licensing details.

## Project Workflow

This project is structured into **7 sequential phases**, each corresponding to a specific Python script and analytical objective. Below is an overview of the workflow:

### Phase 1 — Data Extraction  
**Script:** `01_extraction.py`  
**Dataset Used:** `ENOE_COE2T125.csv`, `ENOE_SDEMT125.csv`  
**Output:** `ENOE_JOIN.csv`

---

#### Description

This script creates an SQLite database and imports two CSV files, ENOE_SDEMT125 and ENOE_COE2T125, into it using a previously defined connection. Then, a LEFT JOIN SQL query is performed to merge both tables, selecting specific variables for the analysis. The resulting table, called ENOE_JOIN, is stored in the database and also exported as a CSV file for documentation and further processing.

During the preliminary inspection, we noticed that the variable eda (age) appears in both tables and could potentially introduce cross discrepancies. However, we decided to use the eda variable from ENOE_SDEMT125 since it contains more records and the numeric differences between the two versions are less than one year on average as the first part of the script shows.

---

#### Objective and Variables

The main goal is to analyze the working socioeconomic population in Mexico, identifying predominant profiles based on income and the factors that influence it.

For this purpose, we selected the `ENOE_SDEMT125` and `ENOE_COE2T125` tables from the National Survey of Occupation and Employment (ENOE), corresponding to the first quarter of the year. These tables, downloaded from INEGI’s official website, contain sociodemographic and occupational data, respectively.

We selected the following key variables to enrich our analysis:

- `gender`
- `age`
- `education level`
- `state`
- `zone` (urban/rural)
- `economic sector`
- `access to medical care`
- `job formality`
- `monthly income`
- `weekly working hours`
- `hourly income`

---

#### Key Decisions and Observations

- All variables were encoded numerically, so a decoding and cleaning process is required.
- The analysis was restricted to individuals within a realistic working-age range.
- We need assign numerical values for years of education using a predefined dictionary.
- A classification is needed to distinguish between formal and informal employment.


### Phase 2 — First Data Cleaning  
**Script:** `02_First_Cleaning.py`

---

#### Description

The first part of this script consists of properly setting the numeric columns as numerical variables and removing missing values from each column. Then, we define functions and dictionaries to decode the categorical variables. Each mapping was previously verified using the ENOE data structure dictionary, which can be consulted at the following link:

[ENOE Data Dictionary (INEGI)](https://www.inegi.org.mx/programas/enoe/)

Next, we filtered the records to retain only individuals with a reasonable working age, between **15 and 65 years old**, to ensure a more realistic sample. We also imputed missing values for the `income_per_hour` variable when possible.

Two new columns were created:

- `grouped_education_years`: contains the average years of education based on a mapping derived from the `education_level` variable.
- `job_formality`: a new binary variable inferred from the type of medical care received, used to indicate job formality.

At the end of the script, the cleaned and decoded dataset—including the two new variables—was inserted into the SQLite database under the name `DATA_ENOE`, and also exported as a CSV file for further analysis.

---

#### Key Decisions and Observations

This step was essential to ensure that the dataset is properly structured and interpretable before any statistical modeling. We needed to:

- Decode categorical variables using official ENOE classifications.
- Filter irrelevant records outside the working-age range.
- Compute derived variables for further analysis.
- Impute missing values when appropriate.

We also noted the need to perform an initial exploratory data analysis in the next phase to:

- Assess the quality of the decoding.
- Detect ambiguous terms.
- Identify extreme outliers in numerical features.


### Phase 3 — Exploratory Data Analysis (EDA)  
**Script**: `03_EDA.py` 
**Dataset Used:** `ENOE_JOIN.csv`  
**Output:** `ENOE_DATA.csv`

#### Description

This script performs the first exploratory analysis of ENOE_JOIN table through a series of visualizations. The main goals are to:

- Validate the decoding of categorical variables  
- Identify inconsistencies in the data  
- Design strategies to address anomalies  

The main findings from each graphic are as follows:

---

##### Correlation Between Numerical Variables (Heat map)  
**Variables**: `income_per_hour`, `monthly_income`, `age`, `grouped_education_years`, `weekly_hours`

- **Details**: There is a moderate correlation between hourly income and education. Monthly income is mainly driven by hourly income and weekly hours. Age and weekly hours show low correlation with hourly income.  
- **Hypothesis**: Higher education leads to better income. Age may have an indirect effect. Monthly income is sensitive to weekly hours.  
- **Anomalies**: Cases with high hours and low income; high income with low education.

---

##### Hourly Income Distribution by Gender (Boxplot)

- **Details**: Male distribution is wider, with higher values. Female distribution is concentrated at lower income levels.  
- **Hypothesis**: There may be a gender wage gap; men may access more profitable sectors.  
- **Anomalies**: Male outliers with income > 1000 MXN/hour; many women with minimum income.

---

##### Hourly Income Distribution (Histogram)

- **Details**: Right-skewed distribution with a mode between 50–75 MXN/hour.  
- **Hypothesis**: Strong wage inequality is present.  
- **Anomalies**: Values > 1000 MXN/hour might be errors or exceptional cases.

---

##### Age Distribution (Histogram)

- **Details**: Peak observed between ages 30–50. Low density among younger and older individuals.  
- **Hypothesis**: Most active working ages are 30–50.  
- **Anomalies**: Unexpected peaks in individuals over 65; very few young workers.

---

##### Gender Distribution (Pie Chart)

- **Details**: More men than women, though not drastically imbalanced.  
- **Hypothesis**: Female underrepresentation may be due to informality or job types.  
- **Anomalies**: Possible underreporting of women.

---

##### Frequency by Education Level (Bar Chart)

- **Details**: Most frequent levels are middle and high school. Some values marked as "unspecified".  
- **Hypothesis**: Middle education dominates the sample.  
- **Anomalies**: Missing data in the "unspecified" category.

---

##### Hourly Income by Job Formality (Boxplot)

- **Details**: Formal workers earn more and show less variability. Informal workers show wider dispersion and more outliers.  
- **Hypothesis**: Job formality improves income stability.  
- **Anomalies**: Some informal workers earn high wages, possibly self-employed.

---

##### Hourly Income by Occupational Position (Boxplot)

- **Details**: Employers earn more and have greater dispersion. Self-employed workers show high variability.  
- **Hypothesis**: Income and risk vary with occupational status.  
- **Anomalies**: Employees with extreme income values.

---

##### Hourly Income by Urban/Rural Zone (Boxplot)

- **Details**: Urban workers have higher income and more dispersion.  
- **Hypothesis**: Urban areas offer better job opportunities.  
- **Anomalies**: Rural outliers could be business owners or data errors.

---

##### Average Hourly Income by State (Bar Chart)

- **Details**: Baja California Sur, Baja California, and Mexico City show the highest average income; Chiapas and Morelos the lowest.  
- **Hypothesis**: Northern and tourist regions tend to pay better.  
- **Anomalies**: Tabasco does not stand out despite its resources.

---

##### Average Hourly Income by Education Level (Bar Chart)

- **Details**: Income increases with educational attainment. Incomplete levels earn less.  
- **Hypothesis**: Completing formal education is key to better income.  
- **Anomalies**: "Unspecified" category with average income.

---

##### Average Hourly Income by Economic Sector (Bar Chart)

- **Details**: Best-paid sectors are social services and extractive industries. Worst are agriculture and retail.  
- **Hypothesis**: Sectors requiring specialized human capital pay more.  
- **Anomalies**: Social services pay more than extractives, unexpectedly.

---

##### Age vs Hourly Income (by Gender) (Scatterplot)

- **Details**: Hourly income tends to increase with age. Male income is more variable. Female income remains low across all ages.  
- **Hypothesis**: Age correlates with experience. Gender wage gap persists.  
- **Anomalies**: Very high income in older men; consistently low female income.

---

#### Conclusions and Observations

The exploratory analysis of income and sociodemographic variables revealed several key patterns and irregularities:

##### Correlations and Income Drivers
- Hourly income shows a moderate positive correlation with years of education, confirming the hypothesis that higher educational attainment leads to better compensation.
- Monthly income is strongly influenced by both hourly income and weekly working hours, while age and weekly hours themselves have limited correlation with hourly pay.
- Notable anomalies include cases of low education but high income, and high work hours with low compensation, which may reflect informal or self-employed workers.

##### Gender Disparities
- Males exhibit higher and more dispersed hourly incomes, while female workers are concentrated in lower-income brackets.
- The results support the hypothesis of a gender wage gap and unequal access to better-paying jobs.
- Male outliers earning above 1000 MXN/hour and many women concentrated near the minimum wage are notable findings.

##### Income Distribution
- The distribution of hourly income is right-skewed, with a peak between 50–75 MXN/hour, indicating a strong inequality in earnings.
- Outliers above 1000 MXN/hour may represent errors or exceptional earners and require further inspection.

##### Demographic Patterns
- Age distribution peaks between 30 and 50 years, the most economically active segment.
- Unexpected densities in workers over 65 suggest continued participation in the labor market or misreported ages.
- Gender distribution is slightly male-dominant, possibly due to sector participation or survey capture biases.

##### Education and Labor Market Position
- Most individuals have middle or high school education. Those with incomplete or "unspecified" education levels show lower average incomes.
- Income increases with educational level, particularly when formal education is completed.
- Employers and self-employed workers earn more on average but show greater variability and risk.

##### Labor Form and Economic Sectors
- Formal workers enjoy more stable and higher incomes, while informal workers exhibit greater income dispersion and more outliers, including high earners likely to be self-employed.
- High-paying sectors include social services and extractive industries, while agriculture and retail lag behind.
- Surprisingly, social services surpass extractives, possibly due to sector-specific dynamics or public vs. private sector influences.

##### Spatial and Regional Insights
- States such as Baja California Sur, Baja California, and Mexico City lead in average hourly wages, while Chiapas and Morelos remain at the bottom.
- These differences support the hypothesis that northern and urbanized/touristic regions offer better economic opportunities.
- Urban workers earn more and show wider income variation, while some rural outliers hint at local entrepreneurship or data quality issues.

##### Summary Hypotheses and Data Issues
- The analysis supports systemic inequalities linked to gender, education, geography, and formality.
- Several anomalies (e.g., high-income individuals with minimal education, unexpected peaks in older age groups) suggest the need for further validation, possibly with cross-referenced datasets or data imputation in the next phase.

Based on these visual analyses, we conclude that:

- It is essential to further explore the relationship between hourly income and the rest of variables.
- We must address the ambiguity in the columns related to education level, job formality, and economic sector.
- Lastly, outliers in the `income_per_hour` variable must be handled properly before performing any predictive modeling.


### Phase 4 — Second Data Cleaning  
**Script:** `04_Second_Cleaning.py`
**Dataset Used:** `ENOE_DATA.csv`  
**Output:** `ENOE_Clean2.csv`

#### Description

This phase refines the dataset by resolving ambiguous values and validating derived variables.

---

##### Categorical Cleaning

We focus on three columns with ambiguous values:

- `education_level`
- `job_formality`
- `economic_sector`

##### Handling `education_level`

- Counted 125 "Unspecified" entries (~0.1%)
- Profiled this group and found strong alignment with the **"Complete Middle School"** category
- **Action taken:** Reassigned to "Complete Middle School"

###### Profile of "Unspecified" group:
- **Gender:** 75 men (60%), 50 women (40%)
- **Job formality:** 53 formal, 68 informal
- **Zone:** 79 urban (63.2%), 46 rural
- **Average age:** 41 years
- **Hourly income:** 54.27 MXN
- **Occupational position:** 109 employees, 15 self-employed, 1 employer
- **Sectors:** Manufacturing, construction, and services

###### Comparison to other groups:
| Education Level         | Avg. Income (MXN/h) | Age | Location      | Job Type         |
|-------------------------|---------------------|-----|----------------|------------------|
| Incomplete Elementary   | ~44                 | >45 | Rural          | Informal         |
| Complete Elementary     | ~49                 | 40–45 | Mixed         | High informality |
| **Complete Middle**     | ~53.89              | 35–45 | Urban/Rural    | Mixed            |
| Upper Middle or Higher  | ~77                 | <40 | Urban          | Professional/Formal |

**Conclusion:**  
Individuals labeled as "Unspecified" in `education_level` are statistically equivalent to those with "Complete Middle School" education.

**Recommendation:** Reassign to "Complete Middle School".

---

##### Handling `job_formality` and `economic_sector`

- `job_formality`: 264 "Unspecified" values
- `economic_sector`: 363 "Unspecified" values

Unlike `education_level`, these lack sufficient auxiliary information for reliable imputation.

**Action taken:**  
 Removed all rows with "Unspecified" in either column to maintain data integrity.

###### Specific issues:

- `job_formality` is crucial to distinguish between employment types. No auxiliary variable available for inference.
- `economic_sector` is key for income segmentation and labor analysis. Cannot be inferred reliably.

Overlap of ambiguities:
- Some records had >1 ambiguous column
- None had all three
- Removing `job_formality` or `economic_sector` ambiguities automatically eliminated overlaps

---

###### Income Validation

To ensure consistency, we compared `income_per_hour` with a calculated value from `monthly_income` and `weekly_hours`.

- Computed relative error for each case
- Only **1 record** exceeded the threshold → flagged for inspection

---

#### Final Outcome

- All key categorical columns cleaned or reassigned
- No remaining "Unspecified" or null values
- `income_per_hour` validated and discrepancies flagged

---

### Phase 5 — Outlier Detection and Treatment  
**Script:** `05_Outlier_Treatment.py`  
**Dataset Used:** `ENOE_Clean2.csv`  
**Output:** `ENOE_Clean3.csv`

---

#### Description 
This script focuses on detecting and handling outliers in three key numeric variables:

- `income_per_hour` (hourly wage)  
- `monthly_income` (monthly salary)  
- `weekly_hours` (weekly hours worked)

The main steps include:

1. **Import and preparation** of the cleaned dataset.
2. **Outlier detection** using the Interquartile Range (IQR) method.
3. **Manual adjustment** of lower thresholds to reflect realistic labor market values.
4. **Treatment of outliers**:
   - Removal of implausible low values.
   - Winsorization of extreme high values.
5. **Statistical summary** before and after treatment.
6. **Boxplot visualization** to illustrate changes.
7. **Export** of the cleaned dataset for the next analysis phase.

---

#### Methodology and Justification

##### Variables Treated

| Variable         | Description                       |
|------------------|-----------------------------------|
| `income_per_hour`| Income earned per hour worked     |
| `monthly_income` | Total income earned per month     |
| `weekly_hours`   | Number of hours worked weekly     |

---

##### Outlier Detection Method

The classical IQR method was applied using a threshold of **k = 1.5**:

- **IQR** = Q3 − Q1  
- **Upper limit** = Q3 + 1.5 × IQR  
- **Lower limit** = Q1 − 1.5 × IQR

However, default lower limits often yielded **unrealistically low or negative values**, particularly for income-related variables, which are **not plausible in the Mexican labor context**.

---

##### Realistic Minimum Thresholds

To better reflect labor market conditions, **realistic lower bounds** were manually defined:

| Variable          | Realistic Lower Bound     |
|------------------|---------------------------|
| `income_per_hour`| 10.0 MXN/hour             |
| `monthly_income` | 1000.0 MXN/month          |
| `weekly_hours`   | 16.5 hours/week           |

These thresholds prevent the removal of **valid low-income** entries, focusing only on **clearly erroneous records**.

---

##### Outlier Treatment Procedures

###### A. Upper Outliers (High Values)

- Values above the upper IQR limit were **capped (winsorized)**.
- This prevents **statistical distortion** from extreme values while preserving the record.

###### B. Lower Outliers (Very Low Values)

- Entries below the **realistic minimum thresholds** were **removed**.
- These are likely due to **data entry errors or invalid reporting**.

###### C. Realistic Lower Outliers (Kept for Analysis)

- Entries below Q1 but above the realistic minimum were **retained** and **flagged**.
- This supports analysis of **vulnerable populations** without skewing statistical metrics.

---

#### Results and Statistical Changes

| Metric          | `income_per_hour` | `monthly_income` | `weekly_hours` |
|-----------------|-------------------|------------------|----------------|
| **Before**      |                   |                  |                |
| Mean            | 63.20             | 10,838           | 43.05          |
| Std. Dev        | 54.00             | 8,118            | 14.36          |
| Min             | 0.01              | 1                | 10.00          |
| Max             | 1,750.00          | 140,000          | 84.00          |
| **After**       |                   |                  |                |
| Mean            | 57.74             | 10,585           | 44.43          |
| Std. Dev        | 30.70             | 5,238            | 11.80          |
| Min             | 10.00             | 1,000            | 17.00          |
| Max             | 129.80            | 22,575           | 68.50          |

After treatment, the dataset exhibits:

- **Lower variance**
- **More representative means**
- **Plausible and bounded min/max values**

---

#### Visualization

Boxplots were generated to **compare distributions before and after treatment**, clearly illustrating:

- Reduction of extreme values
- Normalization of variable spread
- Preservation of meaningful data

---

#### Conclusions
- The outlier treatment **enhanced statistical integrity** and **dataset quality**.
- Extreme values were managed with **a balance between robustness and realism**.
- The methodology **preserved plausible low values**, ensuring fair representation of **vulnerable populations**.
- This step is essential before applying **regression models or any outlier-sensitive algorithms**.

---

### Phase 6 — Multiple Linear Regression  
**Script:** `06_Multiple_Linear_Regression.py`
**Dataset Used:** `ENOE_Clean3.csv`

---

#### Description 
This script performs a comprehensive multiple linear regression analysis using a cleaned dataset (`ENOE_Clean3.csv`). Below is a detailed explanation of each part of the code:

##### Reading data
The dataset is loaded from a CSV file, selecting only relevant numeric variables:
- `income_per_hour`
- `age`
- `grouped_education_years`
- `weekly_hours`
- `monthly_income`

Any missing values are dropped to ensure the regression uses complete and valid observations.

##### Exploratory linearity check
For each predictor variable (`age`, `grouped_education_years`, `weekly_hours`, `monthly_income`), scatterplots with fitted regression lines are plotted against the dependent variable (`income_per_hour`). This visually inspects linear relationships — a key assumption for linear regression.

##### Building the regression model
The independent variables are prepared by adding a constant term (intercept), and an Ordinary Least Squares (OLS) regression model is fitted to predict `income_per_hour` from the predictors.

##### Diagnostic tests of regression assumptions:

- **Normality of residuals:**  
  The distribution of residuals is plotted and tested using the *Jarque-Bera* test to assess if errors follow a normal distribution, which affects inference validity.

- **Homoscedasticity:**  
  The *Breusch-Pagan* test checks whether residuals have constant variance across predicted values.

- **Multicollinearity:**  
  *Variance Inflation Factor (VIF)* values are calculated to detect highly correlated predictors.

- **Independence of errors:**  
  The *Durbin-Watson* test detects autocorrelation in residuals.

##### Box-Cox transformation
To address violations of normality and homoscedasticity, the dependent variable `income_per_hour` is transformed using the Box-Cox method, which finds an optimal lambda parameter to stabilize variance and normalize errors. The regression is refitted and diagnostic tests repeated.

##### Robust standard errors (HC3)
Given persistent heteroscedasticity, the model is finally fitted with robust standard errors (*type HC3*) to produce valid statistical inference even when homoscedasticity fails.

##### Cross-validation
The dataset is split into training and testing subsets (80%-20%). The model is trained with robust errors, and predictive performance is evaluated on the test set using:
- R²
- RMSE
Residuals from predictions are plotted to visually inspect fit quality.

##### Confidence intervals and coefficient interpretation
The model coefficients are extracted with their robust standard errors, and 95% confidence intervals are computed and plotted. This allows assessment of the precision and statistical significance of each predictor’s effect on `income_per_hour`.

**Conclusion:**  
The script provides a rigorous and complete pipeline for multiple linear regression analysis, including assumption testing, transformations, robust inference, and predictive validation.

---

#### Findings and Procedures

##### Variable Evaluation

- **`income_per_hour`:**
  - Outliers were treated during earlier cleaning steps.
  - The distribution is reasonable with a slight right skew.
  - Shows strong positive correlation with `monthly_income`.
  - Ready for regression analysis.

- **`monthly_income`:**
  - Outliers addressed.
  - High correlation with `income_per_hour` confirms expected relationship.
  - Suitable for analysis.

- **`weekly_hours`:**
  - Realistic range without extreme values.
  - Weak but plausible correlation with `income_per_hour`.
  - Valid for regression.

- **`age`:**
  - Restricted between 15 and 65 years old.
  - No visible distortions or anomalies.
  - Included in the model.

- **`grouped_education_years`:**
  - Converted properly from categorical to numerical values.
  - Shows a positive relationship with income.
  - Valid for modeling.

###### Additional Analysis:
- No severe multicollinearity found among numeric predictors (confirmed by VIF).
- Visualizations by gender and education level show coherent patterns.
- The data structure is consistent and robust.

**Conclusion:**  
The dataset is in optimal condition for applying multiple linear regression.

---

##### First Regression Model

###### Variables Used

- **Dependent variable (Y):**  
  `income_per_hour`

- **Independent variables (X):**  
  - `age`  
  - `grouped_education_years`  
  - `weekly_hours`  
  - `monthly_income`

###### Statistical Assumptions Evaluated

###### Normality of Residuals
**Jarque-Bera test results:**
- Statistic = 128095.319  
- p-value = 0.0000  

**Interpretation:**  
The null hypothesis of normality is rejected — residuals are not normally distributed.

###### Homoscedasticity
**Breusch-Pagan test results:**
- LM = 5771.0985, p-value = 0.0000  
- F = 1534.8622, p-value = 0.0000  

**Interpretation:**  
Strong evidence of heteroscedasticity — residual variance is not constant.

###### Multicollinearity
**VIF values:**
- age: 1.08  
- grouped_education_years: 1.18  
- weekly_hours: 1.04  
- monthly_income: 1.15  

**Interpretation:**  
No significant multicollinearity detected among predictors.

###### Independence of Residuals
**Durbin-Watson statistic:** 1.9845  

**Interpretation:**  
No significant autocorrelation in residuals.

###### Linearity and Functional Form
- Positive relationship between `income_per_hour` and `education`/`monthly_income`.
- Negative relationship with `weekly_hours`.
- Residual plots confirm heteroscedasticity and skewed distribution.

**Conclusion:**  
Linear model is justified, though not all assumptions hold perfectly.

---

##### Model Results
- **R²:** 0.941  
- **F-statistic:** 385,400 (p < 0.0001)  
- **Observations:** 96,111  

**Coefficients:**
- Intercept: 49.213  
- age: 0.0285  
- education: 0.1325  
- weekly_hours: -1.1638  
- monthly_income: 0.0055  

---

##### Conclusions and Recommendations

- The model fits the data very well (high R²).
- All predictors are statistically significant.
- Violations of normality and homoscedasticity are present.
- Recommended to apply logarithmic or Box-Cox transformations or use robust standard errors.

---

##### Observations

- The model meets 4 out of the 5 classical assumptions.
- Residuals show significant heteroscedasticity and non-normality.
- Transformations (log, Box-Cox) were ineffective.
- Given the large sample size (n = 96,111), the Central Limit Theorem supports inference validity.

**Solution:**  
Use robust standard errors (HC3) to correct heteroscedasticity effects, ensuring valid hypothesis tests and confidence intervals.

---

##### Regression with Robust Standard Errors

The model fitted with HC3 robust standard errors provides reliable coefficient estimates and confidence intervals.

###### Summary of Coefficients (95% CI):

| Variable                | Coefficient | 95% Confidence Interval     |
|-------------------------|-------------|-----------------------------|
| const (intercept)       | 49.2133     | [48.8272, 49.5994]          |
| age                     | 0.0285      | [0.0246, 0.0324]            |
| grouped_education_years | 0.1325      | [0.1201, 0.1448]            |
| weekly_hours            | -1.1638     | [-1.1705, -1.1570]          |
| monthly_income          | 0.0055      | [0.0054, 0.0055]            |

###### Interpretation:

- **Intercept:**  
  Baseline hourly income when all predictors are zero is ~49.21 units. Mainly a reference point.

- **Age:**  
  Each additional year of age increases hourly income by ~0.0285 units (significant).

- **Education:**  
  Each additional education group adds ~0.1325 units to hourly income (strong effect).

- **Weekly hours:**  
  Negative effect (~-1.1638). Suggests longer work hours might indicate precarious jobs with lower hourly wages.

- **Monthly income:**  
  Small but significant positive effect (0.0055), acting as a control variable.

**Conclusion:**  
All coefficients are statistically significant, with confidence intervals excluding zero — confirming their meaningful influence on hourly income.


### Phase 7 — Clustering Analysis  
**Script:** `07_Clustering.py`
**Dataset Used:** `ENOE_Clean3.csv`

---

#### Description
This script performs an **unsupervised clustering analysis** using the **K-Prototypes algorithm**, which is designed for datasets containing both numerical and categorical variables.

##### Key Steps:
- **Standardization** of numerical variables using z-score normalization.
- **Formatting** of categorical variables.
- **Elbow Method** to determine the optimal number of clusters (k), evaluating the clustering cost from k = 2 to 10.
- **Final Output**: Visual and statistical summaries for each cluster, helping identify key demographic and economic patterns.

---

##### Summary of the Clustering Analysis

###### Preprocessing

The dataset was imported from `ENOE_Clean3.csv`. Numerical and categorical variables were defined and standardized (for numeric ones) to ensure compatibility with the clustering algorithm.

**Variables used:**

- **Numerical:**  
  `age`, `grouped_education_years`, `monthly_income`, `weekly_hours`, `income_per_hour`

- **Categorical:**  
  `gender`, `education_level`, `state`, `zone`, `economic_sector`,  
  `job_formality`, `occupational_position`

###### Clustering Method

The **K-Prototypes** algorithm was used, as the dataset contains both numerical and categorical variables.  
The **Elbow Method** was applied to determine the optimal number of clusters by plotting distortion cost vs. number of clusters (k = 2 to 10).

###### Elbow Method

The elbow point marks where the reduction in cost starts to level off, indicating an appropriate number of clusters.  
After analyzing the plot, **k = 4** was selected to balance **model complexity and interpretability**.

---

#### Findings

##### Cluster Sizes

| Cluster | Observations |
|---------|--------------|
| 0       | 24,836       |
| 1       | 22,557       |
| 2       | 19,601       |
| 3       | 29,117       |

##### Z-Score Averages by Cluster

| Cluster | Age  | Education (Years) | Monthly Income | Weekly Hours | Income/Hour |
|---------|------|-------------------|----------------|---------------|--------------|
| 0       | 1.03 | -0.97             | -0.48          | -0.08         | -0.44        |
| 1       | -0.79| -0.72             | -0.39          | 0.22          | -0.48        |
| 2       | 0.20 | 0.60              | 1.50           | -0.29         | 1.62         |
| 3       | -0.40| 0.98              | -0.30          | 0.09          | -0.35        |

---

##### Cluster Interpretations

###### **Cluster 0 – Highly Educated Formal Workers with High Income**
- **Age:** Older (avg. 35+)
- **Education:** High (college or above)
- **Income:** Very high
- **Hours:** Long hours (>45/week)
- **Efficiency:** High income per hour
- **Gender:** Mostly men
- **Zone:** Primarily urban
- **Job:** Professional or technical
- **Sector:** Tertiary and formal
- **Formality:** Highly formal

---

###### **Cluster 1 – Informal Workers with Low Income and Education**
- **Age:** Mid-range (25–40)
- **Education:** Low (elementary or middle school)
- **Income:** Low
- **Hours:** Long (possible overwork)
- **Gender:** Balanced
- **Zone:** Marginal urban and rural
- **Sector:** Informal, often services
- **Formality:** Predominantly informal
- **Job:** Self-employed or unpaid family workers

---

###### **Cluster 2 – Young Workers with Medium Education and Income**
- **Age:** Young (under 30)
- **Education:** Medium (high school, technical)
- **Income:** Medium
- **Hours:** Standard (30–40 hrs/week)
- **Gender:** Higher proportion of women
- **Zone:** Mostly urban
- **Sector:** Services, commerce
- **Formality:** Mixed
- **Job:** Entry-level or support staff

---

###### **Cluster 3 – Older Adults with Low Education and Limited Participation**
- **Age:** Older (50+)
- **Education:** Low (primary or none)
- **Income:** Low
- **Hours:** Very low (<25/week)
- **Efficiency:** Low income per hour
- **Gender:** More women
- **Zone:** Rural or marginal urban
- **Sector:** Informal or primary
- **Formality:** Informal
- **Job:** Self-employed or unpaid

---

#### Conclusion

This clustering analysis revealed **four distinct socioeconomic profiles** in the Mexican labor market:

1. **Young, low-income workers** with low education and high informality.  
2. **Mid-aged professionals** with decent education, formal jobs, and higher incomes.  
3. **Older individuals** with low participation and minimal income, mostly informal.  
4. **Highly educated, well-paid formal workers**, mostly urban and male.

Thanks to **z-score standardization**, each cluster's deviations from the population average were objectively captured.  
These insights are valuable for **public policy**, **workforce development**, and **market segmentation** strategies.

---

## Visualizations by Phase

Throughout the project, visualizations were generated to support exploration, interpretation, and communication of insights. These figures are stored in the `outputs/figures/` folder, organized by phase.

### Phase 1 — Data Extraction  
No visualizations were generated during this phase.

### Phase 2 — First Data Cleaning  
No visualizations were generated during this phase.

📁 `outputs/figures/phase2/`

### Phase 3 — Exploratory Data Analysis (EDA)  
- Bar plots of categorical variable distributions  
- Missing values overview
- Histograms and boxplots of numeric variables  
- Correlation heatmap  
- Scatter plots by state, gender, and education  
- Sectoral distribution and formality graphs  
- Outlier analysis visuals

📁 `outputs/figures/phase3/`

### Phase 4 — Second Data Cleaning  
No visualizations were generated during this phase.


📁 `outputs/figures/phase4/`

### Phase 5 — Outlier Detection and Treatment  
- Boxplots of `income_per_hour`, `monthly_income`, `weekly_hours` before and after treatment  
- Outlier thresholds visualized
- Distribution of ambiguous values before/after cleaning  
- Visual comparison of variable completeness

📁 `outputs/figures/phase5/`

### Phase 6 — Multiple Linear Regression  
- Residual plots  
- Q-Q plot for normality  
- Scatter plot of actual vs predicted values  
- Confidence and prediction intervals  
- VIF chart and Breusch-Pagan test plot

📁 `outputs/figures/phase6/`

### Phase 7 — Clustering Analysis  
- Elbow plot for optimal `k`  
- Cluster size distribution  
- Radar plot of standardized means (z-score) by cluster  
- Bar plots of cluster-wise categorical variable frequencies

📁 `outputs/figures/phase7/`

---

All graphs are exported in `.png` format and are automatically saved to the corresponding folders by each script. These visuals are crucial for understanding the data, validating models, and interpreting clustering results.

## 8. Summaries & Conclusions

### **Phase 1: Initial Exploration and Encoding**
- All variables were encoded numerically, requiring decoding and cleaning.
- The analysis was restricted to individuals within a realistic working-age range.
- Numerical values for education years were assigned using a predefined dictionary.
- Employment type was classified as formal or informal.

> 🔍 This phase set the foundation for understanding the structure and limitations of the raw ENOE dataset.

---

### **Phase 2: First Data Cleaning**
- Categorical variables were decoded using official ENOE classifications.
- Records outside the working-age range were removed.
- Derived variables were computed.
- Missing values were imputed when appropriate.

> 🔍 This stage emphasized data integrity and revealed the need for an initial EDA to assess decoding quality, detect ambiguous terms, and identify extreme outliers.

---

### **Phase 3: Initial Exploratory Data Analysis**
- Hourly income correlates positively with education level.
- Monthly income is largely explained by hourly pay and working hours.
- Anomalies like low-education high-income individuals emerged.
- Strong gender wage disparities were evident.
- The income distribution was right-skewed with significant outliers.

>  This phase confirmed systemic inequality and informed the need for deeper variable clarification and outlier handling.

---

### **Phase 4: Second Data Cleaning**
- All key categorical columns cleaned or reassigned.
- No remaining "Unspecified" or null values.
- `income_per_hour` values validated and discrepancies flagged.

>  The dataset became analysis-ready, with ambiguities and missing values resolved.

---

### **Phase 5: Outlier Treatment**
- Outliers were handled carefully to preserve realistic variation.
- Extreme values were removed or adjusted with a focus on data robustness.
- Lower-end values were preserved to represent vulnerable groups fairly.

> This step enhanced statistical reliability, preparing the data for predictive modeling.

---

### **Phase 6: Regression Modeling**
- The model satisfied 4 of the 5 classical assumptions.
- Residuals showed heteroscedasticity and non-normality.
- Sample size supports inference via the Central Limit Theorem.
- Standard transformations were ineffective.

> Solution: Robust standard errors (HC3) were used to ensure valid inference and hypothesis testing.

---

### **Phase 7: Clustering Analysis**
- Four distinct labor market clusters were identified:
  1. Young, low-income informal workers with little education.
  2. Mid-aged, formally employed professionals with moderate income.
  3. Older, low-income informal individuals with minimal activity.
  4. Highly educated, well-paid urban workers (mostly male).

> Z-score normalization helped objectively define each profile. These findings support targeted public policy and market segmentation.

## Key Findings

- **Education strongly influences income**: There is a clear positive relationship between years of education and hourly income, validating the hypothesis that educational attainment improves earning potential.

- **Gender disparities are persistent**: Male workers earn significantly more per hour than female workers, and their income distribution is wider, revealing systemic gender-based inequalities in the Mexican labor market.

- **Informality reduces income**: Informal workers consistently earn less than their formal counterparts, regardless of education level or working hours.

- **Extreme cases reveal hidden dynamics**:
  - Some individuals with minimal education earn exceptionally high incomes, suggesting potential roles in self-employment or informal business ownership.
  - Others with high working hours earn very little, possibly reflecting precarious informal jobs.

- **Clustering revealed distinct labor market segments**:
  - Young informal low-income workers.
  - Middle-aged professionals with formal, better-paying jobs.
  - Elderly, low-participation informal individuals.
  - Highly educated urban elite with high formal earnings.

- **Geographic and sectoral inequality**: Workers in urban zones and formal economic sectors have higher incomes and more stable employment conditions.

- **Statistical modeling must account for data quality**: Regression diagnostics showed that robust standard errors were necessary due to heteroscedasticity, despite meeting other assumptions.

- **Z-score standardization improved interpretability**: In the clustering phase, standardizing variables allowed clear differentiation between profiles based on their deviation from average population behavior.

> These findings provide strong empirical evidence for labor inequality across education, gender, geography, and employment formality in Mexico.

---

##  Future Work

While the current analysis provides valuable insights, there are several opportunities for improvement and future exploration:

- **Explore additional predictors**: Further research is needed to examine other potential factors that influence hourly income, such as occupation type, household composition, commuting time, or digital access.

- **Optimize clustering**: Although the clustering phase revealed meaningful patterns, future iterations should consider more advanced optimization techniques (e.g., silhouette score tuning, hierarchical clustering) to improve cluster cohesion and separation.

- **Cluster-specific modeling**: A key objective is to analyze each cluster individually by performing **separate linear regressions** per cluster. This will allow us to:

  - Define more accurate **prediction intervals** for hourly income.
  - Understand which factors are most relevant **within each socioeconomic profile**.
  - Evaluate model assumptions **locally**, accounting for the unique characteristics and constraints of each group.

> This multi-model strategy could yield more targeted and reliable inferences, supporting tailored policy design and improved predictive performance.

## Author

This project was developed by **José Manuel Mendoza Dimas**. His work focuses on applying rigorous mathematical and statistical frameworks to real-world socioeconomic data, with an emphasis on transparency, reproducibility, and interpretability.


Feel free to connect via [LinkedIn](https://www.linkedin.com/in/jos%C3%A9-manuel-mendoza-dimas-530972206/) or reach out for collaboration opportunities.


