def count_char(text, ch):
    count = 0

    for character in text:

        if character == ch:
            count += 1

    return count

text = input("Enter text: ")

ch = input("Enter character to count: ")
result = count_char(text, ch)
print("Count =", result)
