def count_occurences(numbers):
    counts = {}
    for n in numbers:
        counts[n] = counts.get(n,0) + 1
    return counts

test_lists = [[1,2,2,3], [5,5,5], [10,20,10,30,20]]
for i, lst in enumerate(test_lists, 1):
    print(f"list {i}: {count_occurences(lst)}")