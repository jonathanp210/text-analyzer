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

def count_words(text):
    count = 0
    for word in text.split():
        count += 1
    return count

def find_longest_word(text):
    result = ''
    for word in text.split():
        word = word.strip(".,!?")
        if len(word) > len(result):
            result = word
    return result
            

sentence = input("Enter a sentence: ")
print("Vowels:", count_vowels(sentence))
print("Reversed:", reverse_string(sentence))
print("Word Count:", count_words(sentence))
print("Longest Word:", find_longest_word(sentence))

