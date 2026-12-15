from function import is_valid_age
from function import next_year

name = input("name: ")
try:
    age = int(input('age: '))
    if(is_valid_age(age)):
        print(f"{name} will be {next_year(age)} next year.")
    else:
        if(age < 0):
            print("Please enter a positive whole number.")
        else:
            print("Please enter a valid age.")
except ValueError:
    print("Please enter a valid whole number.")