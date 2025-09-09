import pandas as pd
import numpy as np
from statsmodels.stats.proportion import proportions_ztest
import scipy.stats as stats

# Load dataset
df = pd.read_csv("drug_data.csv")

# Test 1: One-sample z-test (is adverse > 5%?)
count = df["adverse"].sum()
nobs = len(df)
stat, pval = proportions_ztest(count, nobs, value=0.05, alternative="larger")
print("Z-test -> stat:", stat, "p-value:", pval)

# Test 2: Chi-square test (does age matter?)
df["age_group"] = np.where(df["age"] < 40, "younger", "older")
contingency = pd.crosstab(df["age_group"], df["adverse"])
chi2, p, dof, expected = stats.chi2_contingency(contingency)
print("Chi-square -> stat:", chi2, "p-value:", p)
