lower = int(input("Enter lower limit: "))
upper = int(input("Enter upper limit: "))
results = []

for i in range(lower, upper + 1):
    if i % 9 == 0 and i % 6 != 0:
        results.append(i)

print(f"numbers divisible by 9 but not 6: {results}")