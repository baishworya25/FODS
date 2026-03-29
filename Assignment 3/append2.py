import csv
import os

def append_record():
    
    name = input("Enter Student name:")
    roll = input("Enter Roll no: ")
    prog = input("Enter Program: ")
    year = input("Enter Year: ")
    grp = input("Enter Group: ")

    file_exits = os.path.isfile('records.csv')
    fields = ['student_name', 'roll_no', 'program', 'year', 'group']

    with open('records.csv', mode='a', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        if not file_exits:
            writer.writeheader()
        writer.writerow({'student_name': name, 'roll_no': roll, 'program': prog, 'year': year, 'group': grp})

    print("Record added sucessfully!")

if __name__ == "__main__":
    append_record()