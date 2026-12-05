def count_vowels(text):
    count = 0
    for char in text.lower():
        if char in "aeiou":
            count += 1
    return count

def reverse_string(text):
    result = ''
    for char in text:
        result = char + result
    return result

sentence = input("Enter a sentence: ")
print("Vowels:", count_vowels(sentence))
print("Reversed:", reverse_string(sentence))


