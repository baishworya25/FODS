'''
This script takes a string input and counts how many times 
each character (excluding spaces) appears. It retuens
the results in a dictionary format.
'''
def key_value(sentence):
    # Initialize an empty dictionary to store character counts
    freq = {}

    # Interate through every character in the provided sentence
    for char in sentence:
        # Check if the character is not a space
        if char != " ":
            # Update the count: get current count (default to 0) and add 1
            freq[char] = freq.get(char, 0) + 1
        # return the completed dictionary after the loop finishes
        return freq

# Get input from the user and display the resulting frequency dictionary    
text = input("Enter a sentence: ")
print(key_value(text))