def analyze_string(text):
    vowels = 0
    digits = 0

    for character in text:

        if character.lower() in "aeiou":
            vowels += 1

        if character >= "0" and character <= "9":
            digits += 1

    return vowels, digits


text = input("Enter a string: ")

vowels, digits = analyze_string(text)

print("Vowels =", vowels)
print("Digits =", digits)
