######################################################################
# STANDARD DEVIATION - REMOVING OUTLIERS

# DATA: https://www.kaggle.com/datasets/saeedomranpour/weight-height
######################################################################

import pandas as pd
import seaborn as sn
import matplotlib.pyplot as plt

hw_df = pd.read_csv("weight-height.csv")
print(hw_df)

print()
print(hw_df.info())
print()
print(hw_df.describe())
print()
print(hw_df.isna().sum())

print()
sn.histplot(hw_df["Height"], kde=True)  # kde = Kernel Density Estimation (draw the line over the histogram)


# As per the standard
# between std and -std -> 68.3%
# between 2*std and -2*std -> 95.5%
# between 3*std and -3*std -> 99.7%

# We can remove 0.3% as outliers
print()
mean = hw_df["Height"].mean()
print("Mean height: ", mean)
print()
std = hw_df["Height"].std()
print("Std of height: ", std)

upper_bound = mean + 3 * std
lower_bound = mean - 3 * std

print("upper_bound:", upper_bound)
print("lower_bound:", lower_bound)

# So less than lower_bound and higher than upper_bound are outliers
outlier_condition = (hw_df["Height"] < lower_bound) | (hw_df["Height"] > upper_bound)
outliers = hw_df["Height"].iloc[outlier_condition]

print(outliers)

print()
print()
hw_df_no_outliers = hw_df["Height"][~outlier_condition].reset_index()
print(hw_df_no_outliers)

plt.show()
