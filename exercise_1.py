"""
Exercise (Normal Distribution and Z Score for Outlier Removal)
You are given bhp.csv which contains property prices in the city of banglore, India. You need to examine price_per_sqft column and do following,

1. Remove outliers using percentile technique first. Use [0.001, 0.999] for lower and upper bound percentiles
2. After removing outliers in step 1, you get a new dataframe.
3. On step(2) dataframe, use 4 standard deviation to remove outliers
4. Plot histogram for new dataframe that is generated after step (3). Also plot bell curve on same histogram
5. On step(2) dataframe, use zscore of 4 to remove outliers. This is quite similar to step (3) and you will get exact same result

"""
# import required modules

import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import norm
import numpy as np

# load data
print()
print("==*" * 30)
print("LOAD DATA")
print("==*" * 30)
bhp_df = pd.read_csv("./datasets/bhp.csv")
print(bhp_df.head())

print()
print("==*" * 30)
print("STATISTICAL INFORMATION")
print("==*" * 30)
print(bhp_df["price_per_sqft"].describe())
print(
    "Above, you can see max is 12000000, which is too much price for price per sqft. Looks like this dataset has some very bad outliers so we will first remove those with percentile and then use z score"
)

print()
print("==*" * 30)
print("DATA DISTRIBUTION (HISTOGRAM)")
print("==*" * 30)
plt.hist(bhp_df["price_per_sqft"], bins=20, rwidth=0.8)
plt.xlabel('Price per square ft')
plt.ylabel('Count')
plt.show()
print("Above chart confirms our understanding that this dataset has some bad outliers. Because we see only one bar with more than 12000 data points but on the right hand side there are data points that have higher value for price per sqft but count of these data points is very tiny compared to 12000 hence we can hardly see any bar")


print()
print("==*" * 30)
print("DATA DISTRIBUTION (HISTOGRAM WITH LOG SCALE)")
print("==*" * 30)
plt.hist(bhp_df["price_per_sqft"], bins=20, rwidth=0.8)
plt.xlabel('Price per square ft')
plt.ylabel('Count')
plt.yscale('log')

plt.show()

#1. Remove ouliers using IQR
upper_bound = 0.999
lower_bound = 0.001

lower_limit, upper_limit = bhp_df['price_per_sqft'].quantile([lower_bound,upper_bound])

print()
print('Lower limit: ',lower_limit)
print('Upper limit: ',upper_limit)

outlier_condition = (bhp_df['price_per_sqft'] < lower_limit) | (bhp_df['price_per_sqft'] > upper_limit)
outliers = bhp_df.iloc[outlier_condition].reset_index()
print()
print('==*'*30)
print(f'{outliers.shape[0]} OUTLIERS FOUND')
print('==*'*30)
print(outliers.sample(10))


non_outliers = bhp_df.iloc[~outlier_condition]
print()
print('==*'*30)
print(f'{non_outliers.shape[0]} NON-OUTLIERS FOUND')
print('==*'*30)
print(non_outliers.sample(10))

print()
print('#Of Removed outliers',bhp_df.shape[0] - non_outliers.shape[0])

#2. Removing outlier using 4 standard deviation
std_pps = non_outliers['price_per_sqft'].std()
mean_pps = non_outliers['price_per_sqft'].mean()
upper_limit_step2 = mean_pps + 4*std_pps
lower_limit_step2 = mean_pps - 4*std_pps

print()
print('Lower limit (step2): ',lower_limit_step2)
print('Upper limit (step2): ',upper_limit_step2)

outlier_condition_step2 = (non_outliers['price_per_sqft'] < lower_limit_step2) | (non_outliers['price_per_sqft'] > upper_limit_step2)
outliers_step2 = non_outliers[outlier_condition_step2]
none_outliers_step2 = non_outliers[(non_outliers['price_per_sqft'] > lower_limit_step2) & (non_outliers['price_per_sqft'] < upper_limit_step2)]

print()
print('==*'*30)
print(f'{outliers.shape} OUTLIERS FOUND (STEP 2)')
print('==*'*30)
print(outliers_step2.sample(10))


print()
print('==*'*30)
print(f'{none_outliers_step2.shape} NONE-OUTLIERS FOUND (STEP 2)')
print('==*'*30)
print(none_outliers_step2.sample(10))

print()
print('#Of Removed outliers',non_outliers.shape[0] - none_outliers_step2.shape[0])



plt.hist(none_outliers_step2["price_per_sqft"], bins=20, rwidth=0.8)
plt.xlabel('Price per square ft')
plt.ylabel('Count')

plt.show()



plt.hist(none_outliers_step2.price_per_sqft, bins=20, rwidth=0.8, density=True)
plt.xlabel('Height (inches)')
plt.ylabel('Count')

rng = np.arange(-5000, none_outliers_step2.price_per_sqft.max(), 100)
plt.plot(rng, norm.pdf(rng,none_outliers_step2.price_per_sqft.mean(),none_outliers_step2.price_per_sqft.std()))

plt.show()

#3. Remove outliers using z-score
mean_non_outliers = non_outliers['price_per_sqft'].mean()
std_non_outliers = non_outliers['price_per_sqft'].std()
non_outliers['z_score'] = (non_outliers['price_per_sqft'] - mean_non_outliers)/std_non_outliers


print()
print('==*'*30)
print('Calculate the z-scores for each data point')
print('==*'*30)
print(non_outliers.sample(10))

recommended_z_score = 4
outlier_condition_step3 = (non_outliers['z_score'] < -recommended_z_score) | (non_outliers['z_score'] > recommended_z_score)
outliers_steps3 = non_outliers[outlier_condition_step3]
non_outliers_steps3 = non_outliers[(non_outliers['z_score'] > -recommended_z_score) & (non_outliers['z_score'] < recommended_z_score)]

print()
print('==*'*30)
print(f'{outliers_steps3.shape[0]} Outliers Found')
print('==*'*30)
print(outliers_steps3.sample(10))

print()
print('==*'*30)
print(f'{non_outliers_steps3.shape[0]} Non-Outliers Found')
print('==*'*30)
print(non_outliers_steps3.sample(10))


print()
print('#Of Removed outliers',non_outliers.shape[0] - non_outliers_steps3.shape[0])

