Password = input("Enter your passwords:")
print("Your password is long enough:" , len(Password) > 8)
print("Your password contains an uppercase letter:" , Password != Password.lower())
print("Your password contains a start with a letter:" , Password[0].isalpha())