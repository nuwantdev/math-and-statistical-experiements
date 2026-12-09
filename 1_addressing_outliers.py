# Preaparing data

import pandas as pd
import numpy as np

my_dict = {
    "Name": ["Nina", "Rob", "Rafiq", "Tao", "Sofia", "Mohan", "Elon Musk"],
    "Salary (USD)": [4000, 5000, 6000, 7000, np.nan, 8000, 10000000],
}
salary_df = pd.DataFrame(my_dict)


# rename columns
salary_df.columns = ['name','salary']
print(salary_df)

# Assign median to the NaN
impute_median_value = salary_df['salary'].median()
salary_df['salary'] = salary_df['salary'].fillna(value=impute_median_value)

print()
print(salary_df)

print()
print(salary_df.describe())

_25th_percentile = salary_df['salary'].quantile(0.25)
_50th_percentile = salary_df['salary'].quantile(0.50)
_75th_percentile = salary_df['salary'].quantile(0.75)
_99th_percentile = salary_df['salary'].quantile(0.99)
print()
print('_25th_percentile:',_25th_percentile)
print('_50th_percentile:',_50th_percentile)
print('_75th_percentile:',_75th_percentile)
print('_95th_percentile:',_99th_percentile)

# Keepin mind we can assign low interpolation and high as well
_25th_percentile_low = salary_df['salary'].quantile(0.25, interpolation='lower')
_25th_percentile_higher = salary_df['salary'].quantile(0.25, interpolation='higher')
print('_25th_percentile_low:',_25th_percentile_low)
print('_25th_percentile_higher:',_25th_percentile_higher)

# Removing all data points beyond 99th percentile
salary_df_cleaned = salary_df.iloc[salary_df['salary'] < _99th_percentile]
print(salary_df_cleaned)


# Check outliers using IQR
Q1=_25th_percentile
Q3=_75th_percentile
IQR = Q3 - Q1
lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR

print()
print('IQR: ',IQR)
print('Lower bound: ',lower_bound)
print('Upper bound: ',upper_bound)

outliers_condition = (salary_df['salary'] < lower_bound) | (salary_df['salary'] > upper_bound)
outliers = salary_df.iloc[outliers_condition]
non_outliers = salary_df.iloc[~outliers_condition]
print('outliers')
print(outliers)
print('non_outliers')
print(non_outliers)

