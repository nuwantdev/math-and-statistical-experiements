######################################################################
# FINDING Z-SCORE

# z-score = (x-mean)/std
######################################################################

import pandas as pd

df = pd.DataFrame(
    {
        "Name": [
            "Rob",
            "Thomas",
            "Nina",
            "Mittal",
            "Sofia",
            "Mohan",
            "Tao",
            "Deepika",
            "Rafiq",
        ],
        "Height": [6.2, 5.7, 4.6, 5.4, 5.9, 4.3, 5.1, 5.2, 4.9],
    }
)

print()
print(df)
print()
mean = df["Height"].mean()
std = df[
    "Height"
].std(
    ddof=0
)  # by default ddof=1, Pandas std() uses ddof=1 by default, meaning it calculates the sample standard deviation.
# population std -> ddof=0 (you are using entire dataset as your sample)
# sample std -> ddof = 1 (you are using a sample dataset of your population)

print("Mean: ", mean)
print("Std: ", std)

df["z_score"] = (df["Height"] - mean) / std

print()
print(df)
print()

# Removing outliers
# A commonly used threshold for detecting outliers using Z-scores is ±3. However,
# the best threshold depends on your dataset and its distribution.

outlier_condition = abs(df["z_score"] > 3)
outliers = df[outlier_condition]
print(outliers)
if outliers.empty:
    print("NO OUTLIERS FOUND")


print()
non_outliers = df[~outlier_condition]
print(non_outliers)
