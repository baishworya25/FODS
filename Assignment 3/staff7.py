'''
This program implements a Staff Management System that records employee details
into a persistent CSV (Comma Seprated Values) file. It defines a 'Staff' class
to structure employee data and a 'manage-staff' function to hanfle user input,
file appending (with automatic header generation), and data retrieval.
'''
import csv
import os

class Staff:
    def __init__(self, emp_id, full_name, address, phone_number, marital_status, dependents, salary):
        # Correctly assigning attributes and creating a data list for CSV writing
        self.emp_id = emp_id
        self.full_name = full_name
        self.address = address
        self.phone_number = phone_number
        self.marital_status = marital_status
        self.dependents = dependents
        self.salary = salary

        # Store all attributes in a list format for easy CSV writing
        self.data = [emp_id, full_name, address, phone_number, marital_status, dependents, salary]

def manage_staff():
    try:
        print("--- Enter Staff Details ---")
        # Collect user input and instantiate the staff class
        new_staff = Staff(
            input("ID: "), input("Name: "), input("Address: "),
            input("Phone: "), input("Marital Status: "), 
            input("Dependents: "), input("Salary: ")
        )

        # Check if the file exists already to decide if we need to write headers
        file_exists = os.path.isfile('staff.csv')

        # Open the CSV file in append mode ('a')
        with open('staff.csv', 'a', newline='') as f:
            writer = csv.writer(f)
            # Add header if it's a new file
            if not file_exists:
                writer.writerow(['ID', 'Name', 'Address', 'Phone', 'Status', 'Dependents', 'Salary'])
            # Write the employee data list to the file
            writer.writerow(new_staff.data)
        print("\nStaff data saved successfully!")   
        # Viewing staff list (Question 7 Requirement)
        view = input("\nWould you like to view the staff list? (yes/no): ").lower()
        if view == 'yes':
            print("\n--- Current Staff List ---")
            with open('staff.csv', 'r') as f:
                reader = csv.reader(f)
                for row in reader:
                    # Print each row (list) found in the CSV
                    print(row)

    except Exception as e:
        # Catch any unexpected errors
        print(f"An error occurred: {e}")

# Entry point for the application
if __name__ == "__main__":
    manage_staff()