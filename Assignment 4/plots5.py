'''
This program reads health data from a CSV and generates
scatter plots to visualize relationships between different variables.
'''
import pandas as pd
import matplotlib.pyplot as plt

def plot_health_data():
    try:
        # Loading the dataset into a Pandas DataFrame
        df = pd.read_csv('health_data.csv')

        #Defining the list of variables to compare for the scatter plots
        plots = [
            ('weight', 'height', 'Weight vs height'),
            ('age', 'weight', 'Age vs Weight'),
            ('height', 'age', 'height vs age'),
            ('gender', 'height', 'gender vs height'),
            ('gender', 'weight', 'Gender vs weight')
        ]

        # Looping through the list to create 5 seprate plots
        for x_col, y_col, title in plots:
            plt.figure(figsize=(8, 5))
            plt.scatter(df[x_col], df[y_col])
            plt.title(title)
            plt.xlabel(x_col.capitalize())
            plt.ylabel(y_col.capitalize())
            plt.show() # Opens the plot window for the screenshot

    except FileNotFoundError:
        print("Error: health_data.csv not found.")

if __name__ == "__main__":
    plot_health_data()