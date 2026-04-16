'''
This program calculates BMI and maps it to five specific
health status catagories as required by the assignment breif.
'''
import pandas as pd

def calculate_health():
    # Read the data
    df = pd.read_csv('health_data.csv')
    
    #Calculate BMI (weight / height^2)
    # Assumes height is in meters (e.g., 1.75)
    df['BMI'] = df['weight'] / (df['height'] ** 2)
   
   #Define categorization logic for 5 specific status levels 
    def get_status(bmi):
        if bmi < 18.5: return "Underweight"
        elif 18.5 <= bmi <= 24.9: return "Healthy range"
        elif 25 <= bmi <= 29.9: return "Overweight risk"
        elif 30 <= bmi <= 34.9: return "High risk of diabities/heart disease"
        else: return "High risk"

    # Apply the function to the DataFrame
    df['Health_Status'] = df['BMI'].apply(get_status)
    
    # Displaying the resulting table for the assignment report
    print(df[['weight', 'height', 'BMI', 'Health_Status']])

if __name__ == "__main__":
    calculate_health()