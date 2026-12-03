def validate_access(code):

    if len(code) < 6:
        return "Invalid"

    has_digit = False
    has_uppercase = False

    for character in code:

        if character >= "0" and character <= "9":
            has_digit = True

        if character >= "A" and character <= "Z":
            has_uppercase = True

    if has_digit and has_uppercase:
        return "Valid"
    else:
        return "Invalid"
    
code = input("Enter access code: ")
print(validate_access(code))
