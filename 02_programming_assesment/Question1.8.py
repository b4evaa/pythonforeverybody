def create_data(n):
    data = []

    for i in range(n):
        number = int(input("Enter an integer: "))
        data.append(number)

    return data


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


def remove_value(data, value):
    new_list = []

    for number in data:
        if number != value:
            new_list.append(number)

    return new_list


def find_min(data):
    smallest = data[0]

    for number in data:
        if number < smallest:
            smallest = number

    return smallest


def compute_total(data):
    total = 0

    for number in data:
        total += number

    return total


def shift_right(data):
    if len(data) == 0:
        return data

    last = data[-1]

    for i in range(len(data) - 1, 0, -1):
        data[i] = data[i - 1]

    data[0] = last

    return data


def unique(data):
    new_list = []

    for number in data:
        if number not in new_list:
            new_list.append(number)

    return new_list

n = int(input("How many integers do you want to enter? "))

data = create_data(n)

choice = 0

while choice != 8:

    print("\n===== MENU =====")
    print("1. Display the list")
    print("2. Count positive/negative/zero values")
    print("3. Remove a value")
    print("4. Find minimum")
    print("5. Compute total")
    print("6. Shift list")
    print("7. Display unique values")
    print("8. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        print("List:", data)

    elif choice == 2:
        positive, negative, zero = count_types(data)

        print("Positive =", positive)
        print("Negative =", negative)
        print("Zero =", zero)

    elif choice == 3:
        value = int(input("Enter the value to remove: "))

        data = remove_value(data, value)

        print("New list:", data)

    elif choice == 4:
        print("Minimum =", find_min(data))

    elif choice == 5:
        print("Total =", compute_total(data))

    elif choice == 6:
        data = shift_right(data)

        print("Shifted list:", data)

    elif choice == 7:
        print("Unique values:", unique(data))

    elif choice == 8:
        print("Program ended.")

    else:
        print("Invalid choice.")
