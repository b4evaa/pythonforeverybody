
positive_count = 0
negative_count = 0
zero_count = 0

while True:
    number = int(input("Enter a number (-1 to stop): "))

    if number == -1:
        break

    if number > 0:
        print("Positive")
        positive_count += 1
    elif number < 0:
        print("Negative")
        negative_count += 1
    else:
        print("Zero")
        zero_count += 1

print("Positive:", positive_count)
print("Negative:", negative_count)
print("Zero:", zero_count)
