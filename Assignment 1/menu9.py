pos_sum = 0
neg_sum = 0

while True:
    choice = input("\nEnter a number (or type 'exit' to stop): ")
    if choice.lower() == 'exit':
        break

    val =float(choice)
    if val > 0:
        pos_sum += val
    elif val < 0:
        neg_sum += val

print(f"Total Positive Sum: {pos_sum}")
print(f"Total Negative sum: {neg_sum}")