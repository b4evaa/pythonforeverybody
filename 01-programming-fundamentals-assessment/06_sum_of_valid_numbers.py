
positive_sum = 0

while True:
    number = int(input("Enter an integer (0 to stop): "))

    if number == 0:
        break

    if number > 0:
        positive_sum += number

print("Sum of positive numbers:", positive_sum)
