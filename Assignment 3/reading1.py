'''
Description: This program reads student records from 'records.csv' 
and displays the Name, Roll No, Program, Year, and Group in a clean format.
'''
import csv

def read_student_records():
    try:
        # 'r' means Read mode
        with open('records.csv', mode='r') as file:
            # DictReader uses the first line of the CSV as keys
            csv_reader = csv.DictReader(file)
            
            print(f"{'Name':<15} {'Roll No':<10} {'Program':<15} {'Year':<8} {'Group'}")
            print("-" * 60)
            
            for row in csv_reader:
                print(f"{row['student_name']:<15} {row['roll_no']:<10} {row['program']:<15} {row['year']:<8} {row['group']}")
                
    except FileNotFoundError:
        print("Error: The file 'records.csv' was not found in this folder.")

# Call the function to run it
if __name__ == "__main__":
    read_student_records()