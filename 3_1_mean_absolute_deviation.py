######################################################################
# MEAN ABSOLUTE DEVIATION (MAD)
# This scenario, MAD is not ENOUGH to decide data spreadness
######################################################################
import pandas as pd
import math

df1 = pd.DataFrame(
    {
        "Name": ["Mohan", "Andrea", "Sofia", "Joe", "Virat", "Abdul"],
        "Score": [75, 72, 68, 65, 67, 73],
    }
)

df2 = pd.DataFrame(
    {
        "Name": ["Mohan", "Andrea", "Sofia", "Joe", "Virat", "Abdul"],
        "Score": [74, 74, 66, 66, 72, 68],
    }
)

print(df1)
print()
print(df2)

# Calculate Mean Absolute Deviation (MAD)
df1["Abs(Score-Avg)"] = abs(df1["Score"] - df1["Score"].mean())
print(df1)
mad_df1 = df1["Abs(Score-Avg)"].mean()
print("MAD_df2", mad_df1)

print()
df2["Abs(Score-Avg)"] = abs(df2["Score"] - df2["Score"].mean())
print(df2)
mad_df2 = df2["Abs(Score-Avg)"].mean()
print("MAD_df2", mad_df2)

# Conclusion
if mad_df1 > mad_df2:
    print(
        f"Since MAD of df1 {mad_df1} > MAD of df2 {mad_df2} df1 data are more spread than df2 data"
    )
elif mad_df1 < mad_df2:
    print(
        f"Since MAD of df1 {mad_df1} < MAD of df2 {mad_df2} df2 data are more spread than df1 data"
    )
else:
    print("Unable to decide the deveation of data")


# Comeup with a different approach
# Adding new column to the same data frames as follows,
print()
df1["Abs(Score-Avg)^2"] = df1["Abs(Score-Avg)"] ** 2
new_mad_df1 = math.sqrt(df1["Abs(Score-Avg)^2"].mean())
print(df1)
print(new_mad_df1)

print()
df2["Abs(Score-Avg)^2"] = df2["Abs(Score-Avg)"] ** 2
new_mad_df2 = math.sqrt(df2["Abs(Score-Avg)^2"].mean())
print(df2)
print(new_mad_df2)

if new_mad_df1 > new_mad_df2:
    print(
        f"Since MAD of df1 {new_mad_df1} > MAD of df2 {new_mad_df2} df1 data are more spread than df2 data"
    )
elif new_mad_df1 < new_mad_df2:
    print(
        f"Since MAD of df1 {new_mad_df1} < MAD of df2 {new_mad_df2} df2 data are more spread than df1 data"
    )
else:
    print("Unable to decide the deveation of data")