'''
this program defines a 'learner' class to manage student information.
it captures personal and academic details such as roll number, name,
address, and program. the script allows for dynamic user input to 
create a learner object and then displays a formatted profile summary.
'''

# Define the learner class to represent student entities
class Learner:
    def __init__(self, roll_no, full_name, address, enrollment_year, program, group):
        # the constructor initializes all the specific attributes for a learner instance
        self.roll_no = roll_no
        self.full_name = full_name
        self.address = address
        self.enrollment_year = enrollment_year
        self.program = program
        self.group = group

    def display(self):
        # Method to print a formatted summary of the learner's profile to the console
        print(f"\n--- Learner Profile ---")
        print(f"Name: {self.full_name}\nRoll: {self.roll_no}\nProgram: {self.program}")

# Main execution logic
if __name__ == "__main__":
    # Create an instance of 'learner' by taking input directly into the constructor.
    # Note: these inputs will be passed as strings to the __init__ method.
    l = Learner(
        input("Roll: "), 
        input("Name: "), 
        input("Adsress: "),
        input("Year"), 
        input("Program: "), 
        input("Group: ")
    )

    # Call the display method to show the captured information
    l.display()