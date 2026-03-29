marks = []
for i in range(1, 7):
    marks.append(float(input(f"Enter marks for subject {i}: ")))

total = sum(marks)
average = total / 6
percentage = (total / 600) * 100 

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

print(f"\nTotal: {total}, Average: {average:2f}, Percentage: {percentage:.2f}%")
print(f"Result: {grade}")