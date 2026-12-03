def find_min(data):
    smallest = data[0]

    for number in data:
        if number < smallest:
            smallest = number

    return smallest

n = int(input("How many integers do you want to enter? "))
data = []
for i in range(n):
    number = int(input("Enter an integer: "))
    data.append(number)
print("Data:", data)
smallest = find_min(data)
print("Minimum =", smallest)
