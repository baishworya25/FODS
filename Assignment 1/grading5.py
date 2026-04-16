'''
This program calculates the acadamic performance of a student across 6 subjects.
It computes the total marks, average and percentage, then assigns a 
division/grade based on specific percentage thresholds. 
'''

# Input stage: Using a loop to collect marks for 6 different subjects
marks = []
for i in range(1, 7):
    # Appending each input to a list after converting it to a float
    marks.append(float(input(f"Enter marks for subject {i}: ")))

# Processing Stage: mathematical calculations
total = sum(marks) # adding all elements in the list 
average = total / 6 # Calculating the mean
percentage = (total / 600) * 100 # Calculating percentage (assuming 100 marks per subject)

# logic stage: Determining the grade/division based on the percentage achieved
if percentage >= 85:
    grade = "Distinction"
elif percentage >= 70:
    grade = "First Division"
elif percentage >= 55:
    grade = "Second Division" 
elif percentage >= 45:
    grade = "Third Division"
else:
    grade = "Fail"

# Output stage: Displaying the calculated statistics and final result
# Using formatting (:2f) to keep the decimals clean in the output
print(f"\nTotal: {total}, Average: {average:2f}, Percentage: {percentage:.2f}%")
print(f"Result: {grade}")