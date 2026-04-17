'''
Description: Reads health_data.csv and calculates BMI and Health_Status for each record using pandas.
'''

import pandas as pd

#read csv file
df = pd.read_csv("health_data.csv")

#calculate BMI
df["BMI"] = df["weight"] / df["height"]

#determine health status
def get_status(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif bmi <= 24.9:
        return "Healthy range"
    elif bmi <= 29.9:
        return "Overweight risk"
    elif bmi <= 34.9:
        return "High risk"
    else:
        return "Critical condition"

#store the result in a new column
df["Health_Status"] = df["BMI"].apply(get_status)

#print final dataframe
print(df)
