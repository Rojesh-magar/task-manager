name = input("name: ")
try:
    age = int(input('age: '))
    if age < 0:
        print("Age can't be negative.")
    elif age > 98:
        print("Age too high")
    else:
        print(f"{name} will be {age + 1} next year.")
except ValueError:
    print("Please enter a valid whole number.")