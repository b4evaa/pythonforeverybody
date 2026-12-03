def remove_value(data, value):
    new_list = []

    for number in data:
        if number != value:
            new_list.append(number)

    return new_list

n = int(input("How many integers do you want to enter? "))
data = []
for i in range(n):
    number = int(input("Enter an integer: "))
    data.append(number)

print("Original list:", data)
value = int(input("Enter the value to remove: "))
data = remove_value(data, value)
print("New list:", data)
