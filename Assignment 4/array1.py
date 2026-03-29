
import numpy as np

def calculate_array_stats():
    data = np.array([10, 20, 30, 40, 50])
    
    total_sum = np.sum(data)
    mean_val = np.mean(data)
    max_val = np.max(data)
    min_val = np.min(data)
    
    print(f"Array: {data}")
    print(f"Total Sum: {total_sum}")
    print(f"Mean Value: {mean_val}")
    print(f"Largest Value: {max_val}")
    print(f"Smallest Value: {min_val}")

if __name__ == "__main__":
    calculate_array_stats()