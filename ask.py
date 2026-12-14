name = input("name: ")
try:
    age = int(input('age: '))
    print(f"{name} will be {age + 1} next year.")
except ValueError:
    print("That's not a number.")