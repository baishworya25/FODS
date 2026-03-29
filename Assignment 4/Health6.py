import pandas as pd

def calculate_health():
    df = pd.read_csv('health_data.csv')
    
    df['BMI'] = df['weight'] / (df['height'] ** 2)
   
    def get_status(bmi):
        if bmi < 18.5: return "Underweight"
        elif 18.5 <= bmi <= 24.9: return "Healthy range"
        elif 25 <= bmi <= 29.9: return "Overweight risk"
        else: return "High risk"
        
    df['Health_Status'] = df['BMI'].apply(get_status)
    
    print(df[['weight', 'height', 'BMI', 'Health_Status']])

if __name__ == "__main__":
    calculate_health()