
number = int(input("Enter a number between 1 and 10: "))

if number < 1 or number > 10:
    print("Error: Number must be between 1 and 10.")
else:
    for multiplier in range(1, 11):
        answer = number * multiplier
        print(number, "*", multiplier, "=", answer)
