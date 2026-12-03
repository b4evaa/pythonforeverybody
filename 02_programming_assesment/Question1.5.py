def compute_total(data):
    total = 0

    for number in data:
        total += number

    return total

n = int(input("How many integers do you want to enter? "))
data = []
for i in range(n):
    number = int(input("Enter an integer: "))
    data.append(number)

print("Data:", data)
total = compute_total(data)
print("Total =", total)
