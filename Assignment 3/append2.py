'''
This script collects student details from the user and appends
them to a CSV file. It automatically detects if the file exists
to ensure headers are only written once.
'''
import csv
import os

def append_record():
    # Collect student information from user input
    name = input("Enter Student name:")
    roll = input("Enter Roll no: ")
    prog = input("Enter Program: ")
    year = input("Enter Year: ")
    grp = input("Enter Group: ")

    # check if 'record.csv' already exists in the directory
    # This prevents duplicate headers when appending new data
    file_exits = os.path.isfile('records.csv')

    # define the column names for the CSV structure
    fields = ['student_name', 'roll_no', 'program', 'year', 'group']

    # Open the file in 'a' (append) mode
    # 'Newline=''' prevents extra black lines in some operating systems
    with open('records.csv', mode='a', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=fields)

        # If this is a brand new file, write the header row first
        if not file_exits:
            writer.writeheader()

        # Append the new student record as a row in the CSV
        writer.writerow({'student_name': name, 'roll_no': roll, 'program': prog, 'year': year, 'group': grp})

    print("Record added sucessfully!")
# Ensure the function only runs if the script is executed directly
if __name__ == "__main__":
    append_record()