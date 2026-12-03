def unique(data):
    new_list = []

    for number in data:
        if number not in new_list:
            new_list.append(number)

    return new_list

n = int(input("How many integers do you want to enter? "))
data = []
for i in range(n):
    number = int(input("Enter an integer: "))
    data.append(number)

print("Original list:", data)
new_data = unique(data)
print("Unique values:", new_data)
