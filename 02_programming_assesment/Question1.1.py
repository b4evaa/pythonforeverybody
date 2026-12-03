def create_data(n):
    data = []

    for i in range(n):
        value = int(input("Enter an integer: "))
        data.append(value)

    return data

n = int(input("How many integers do you want to enter? "))

data = create_data(n)

print("Data:", data)
