def shift_right(data):
    if len(data) == 0:
        return data

    last = data[-1]

    for i in range(len(data) - 1, 0, -1):
        data[i] = data[i - 1]

    data[0] = last

    return data

n = int(input("How many integers do you want to enter? "))
data = []

for i in range(n):
    number = int(input("Enter an integer: "))
    data.append(number)
print("Original list:", data)
data = shift_right(data)
print("Shifted list:", data)
