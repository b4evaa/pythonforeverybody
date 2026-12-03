number = int(input("Enter a positive integer greater than 1: "))

if number <= 1:
    print("Number must be greater than 1.")
else:
    is_prime = True

    for divisor in range(2, number):
        if number % divisor == 0:
            is_prime = False

    if is_prime:
        print("Prime Number")
    else:
        print("Not a prime number")
