def count_types(data):
    positive = 0
    negative = 0
    zero = 0

    for number in data:
        if number > 0:
            positive += 1
        elif number < 0:
            negative += 1
        else:
            zero += 1

    return positive, negative, zero

n = int(input("How many integers? "))

data = []

for i in range(n):
    
    number = int(input("Enter an integer: "))
    data.append(number)

positive, negative, zero = count_types(data)
print("Positive =", positive)
print("Negative =", negative)
print("Zero =", zero)
