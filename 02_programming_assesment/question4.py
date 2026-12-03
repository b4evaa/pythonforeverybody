def middle_word(sentence):
    words = sentence.split()

    middle = (len(words) - 1) // 2

    return words[middle]

sentence = input("Enter a sentence: ")
print("Middle word:", middle_word(sentence))
