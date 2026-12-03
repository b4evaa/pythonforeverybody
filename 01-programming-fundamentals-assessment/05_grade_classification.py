
mark = int(input("Enter a mark between 0 and 100: "))

if mark < 0 or mark > 100:
    print("Error: Mark must be between 0 and 100.")
elif mark >= 75:
    print("Distinction")
elif mark >= 60:
    print("Credit")
elif mark >= 50:
    print("Pass")
else:
    print("Fail")
