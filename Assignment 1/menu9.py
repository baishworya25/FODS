'''
This script promotes the user to enter numbers continuously.
It calculates the seprate totals of all positive and negative 
inputs and stops when the user types 'exit'.
'''
# Initialize accumulators for positive and negative numbers
pos_sum = 0
neg_sum = 0

# Start an infinite loop to continuously take user input
while True:
    choice = input("\nEnter a number (or type 'exit' to stop): ")

    # Check for the exit condition first
    if choice.lower() == 'exit':
        break

    # Convert the input string to a float for mathematical operations
    val =float(choice)

    # Sort the number into the appropriate bucket based on its value
    if val > 0:
        pos_sum += val
    elif val < 0:
        neg_sum += val

# Display the final calculated totals
print(f"Total Positive Sum: {pos_sum}")
print(f"Total Negative sum: {neg_sum}")