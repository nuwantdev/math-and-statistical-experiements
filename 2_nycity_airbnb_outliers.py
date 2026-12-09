######################################################################
# ADDRESSING NY CITY AIRBNB OPEN DATA - REMOVING OUTLIERS

# DATA: https://www.kaggle.com/datasets/dgomonov/new-york-city-airbnb-open-data/data
######################################################################

# import neccessary modules
import pandas as pd
import matplotlib.pyplot as plt

# Load data
airbnb_df = pd.read_csv('airbnb_nyc_2019.csv')
print(airbnb_df)

print()
print('=='*60)
print("Info")
print('=='*60)
print(airbnb_df.info())

print()
print('=='*60)
print("Statistical Information")
print('=='*60)
print(airbnb_df.describe())

print()
print('=='*60)
print("Missing Value Information")
print('=='*60)
print(airbnb_df.isna().sum())

# Detect outliers using IQR method
# IQR = Q3 - Q1
# Lower = Q1 - 1.5 * IQR
# Upper = Q3 + 1.5 * IQR


numerical_cols = ['price','minimum_nights','number_of_reviews','reviews_per_month','calculated_host_listings_count','availability_365']
outlier_masks = {}
for col in numerical_cols:
    # Calculate Q1 and Q3
    Q1 = airbnb_df[col].quantile(0.25)
    Q3 = airbnb_df[col].quantile(0.75)

    # Calculate IQR
    IQR = Q3- Q1

    # Calculate lower and upper limits
    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR

    # Identify outliers
    outliers = (airbnb_df[col] < lower_bound) | (airbnb_df[col] > upper_bound)

    # Store outlier mask
    outlier_masks[col] = outliers

    # Display results
    print()
    print()
    print(f"\nColumn: {col}")
    print(f"Lower Bound: {lower_bound}")
    print(f"Upper Bound: {upper_bound}")
    print(f"Outliers Count: {outliers.sum()}")
