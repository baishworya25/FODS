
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
        self.data = [emp_id, full_name, address, phone_number, marital_status, dependents, salary]

def manage_staff():
    try:
        print("--- Enter Staff Details ---")
        new_staff = Staff(
            input("ID: "), input("Name: "), input("Address: "),
            input("Phone: "), input("Marital Status: "), 
            input("Dependents: "), input("Salary: ")
        )

        file_exists = os.path.isfile('staff.csv')
        with open('staff.csv', 'a', newline='') as f:
            writer = csv.writer(f)
            # Add header if it's a new file
            if not file_exists:
                writer.writerow(['ID', 'Name', 'Address', 'Phone', 'Status', 'Dependents', 'Salary'])
            writer.writerow(new_staff.data)
        print("\nStaff data saved successfully!")   # 3. Viewing staff list (Question 7 Requirement)
        view = input("\nWould you like to view the staff list? (yes/no): ").lower()
        if view == 'yes':
            print("\n--- Current Staff List ---")
            with open('staff.csv', 'r') as f:
                reader = csv.reader(f)
                for row in reader:
                    print(row)

    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    manage_staff()