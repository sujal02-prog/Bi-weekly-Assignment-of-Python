'''
Description: Creates a health dataset, saves it as a CSV file, reads the file, and generates scatter plots using pandas and matplotlib.
'''

import pandas as pd
import matplotlib.pyplot as plt

data = {  #random data
    "age": [18, 20, 22, 25, 30],
    "weight": [55, 60, 65, 70, 75],
    "height": [150, 160, 165, 170, 175],
    "gender": ["Male", "Female", "Male", "Female", "Male"] 
}  

#convert to dataframe
df = pd.DataFrame(data)

#save to csv file
df.to_csv("health_data.csv", index=False)

print("CSV file created successfully!\n")

#read the csv file
df = pd.read_csv("health_data.csv")

print("Dataset:")
print(df.head(), "\n")

#function for plotting
def plot_scatter(x, y, title):
    plt.scatter(df[x], df[y])
    plt.title(title)
    plt.xlabel(x)
    plt.ylabel(y)
    plt.show()

#scatter plot
plot_scatter("weight", "height", "Weight vs Height")
plot_scatter("age", "weight", "Age vs Weight")
plot_scatter("height", "age", "Height vs Age")
plot_scatter("gender", "height", "Gender vs Height")
plot_scatter("gender", "weight", "Gender vs Weight")