from datetime import datetime

def perform_math():
    while True:
        try:
            user_input = input("Enter integers seprated by space (or 'exit' to quit): ")
            if user_input.lower() == 'exit':
                break

            nums = [int(x) for x in user_input.split()]
            if len(nums) < 2:
                print("please enter at least two numbers.")
                continue

            res_add = sum(nums)
            res_sub = nums[0] - sum(nums[1:])

            with open("math_history.txt", "a") as f:
                timestamp = datetime.now() .strftime("%Y-%m-%d %H:%M:%S")
                f.write(f"[{timestamp}] Input: {nums} | Add: {res_add}, Sub: {res_sub}\n")

        except ValueError:
            print("Invalid input. Please enter numbers only.")

    print("\n--- Saved Results ---")
    with open("math_history.txt", "r") as f:
        print(f.read())

if __name__ == "__main__":
    perform_math()