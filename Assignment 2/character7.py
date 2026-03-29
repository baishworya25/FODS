def key_value(sentence):
    freq = {}
    for char in sentence:
        if char != " ":
            freq[char] = freq.get(char, 0) + 1
        return freq
    
text = input("Enter a sentence: ")
print(key_value(text))