class Learner:
    def __init__(self, roll_no, full_name, address, enrollment_year, program, group):
        self.roll_no = roll_no
        self.full_name = full_name
        self.address = address
        self.enrollment_year = enrollment_year
        self.program = program
        self.group = group

    def display(self):
        print(f"\n--- Learner Profile ---")
        print(f"Name: {self.full_name}\nRoll: {self.roll_no}\nProgram: {self.program}")

if __name__ == "__main__":
    l = Learner(
        input("Roll: "), 
        input("Name: "), 
        input("Adsress: "),
        input("Year"), 
        input("Program: "), 
        input("Group: ")
    )
    l.display()