'''
This program identifies all prime numbers numbers within a user-defined range.
It also calculates the total count of primes found out their collective sum,
demostrating nested loops and mathematical optimization.
'''

# Input Stage: Defining the boundaries for the search
start = int(input("Enter start of range: "))
end = int(input("Enter end of range: "))
primes = []

# processing Stage: Iterating through the range
for num in range(start, end + 1):
    # Prime numbers must be greater than 1 
    if num > 1:
        # Optimization: Only check divisors up to the square root of the number
        for i in range(2, int(num**0.5) + 1):
            if (num % i) == 0:
                # if a divisor is found, it's not prime; break the inner loop
                break
        else:
            # the 'else' belongs to the 'for' loop; it runs if no 'break' occurred
            primes.append(num)

# Output stage: Displaying the results and statistical summary
print(f"Primes: {primes}")
print(f"Count: {len(primes)}")
print(f"Sum: {sum(primes)}")