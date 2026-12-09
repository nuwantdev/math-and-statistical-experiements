######################################################################
# MEAN ABSOLUTE DEVIATION (MAD)
######################################################################
import pandas as pd

df1 = pd.DataFrame(
    {
        "Name": ["Mohan", "Andrea", "Sofia", "Joe", "Virat", "Abdul"],
        "Score": [75, 72, 68, 65, 67, 73],
    }
)

df2 = pd.DataFrame(
    {
        "Name": ["Mohan", "Andrea", "Sofia", "Joe", "Virat", "Abdul"],
        "Score": [93, 96, 43, 47, 51, 90],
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
else:
    print(
        f"Since MAD of df1 {mad_df1} < MAD of df2 {mad_df2} df2 data are more spread than df1 data"
    )
