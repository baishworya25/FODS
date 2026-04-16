'''
This program identifies and lists all integers within a specific range 
that are divisible by 9 but are NOt divisible by 6.
It demostrates the use of the modulus operator and logical operators.
'''

# Input Stage: Requesting the range boundaries from the user
lower = int(input("Enter lower limit: "))
upper = int(input("Enter upper limit: "))
results = []

# processing Stage: Iterating through the specified range
for i in range(lower, upper + 1):
    # The condition: 'i % 9 == 0' checks for divisibility by 9
    # The condition: 'i % 6 != 0' ensures it is not a multiple of 6
    if i % 9 == 0 and i % 6 != 0:
        results.append(i)

# Output Stage: Printing the filtered list of numbers
print(f"numbers divisible by 9 but not 6: {results}")