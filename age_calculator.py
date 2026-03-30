from datetime import datetime

name = input("Enter Your Name: ")

try:
    birth_year = int(input("Enter your birth year: "))
    current_year = datetime.now().year

    if birth_year > current_year:
        print("🚨 Please enter a valid birth year.")
    else:
        age = current_year - birth_year

        print(f"\nHello, {name}! 👋")
        print(f"You are {age} years old 📍")

        if age == 0:
            print("You are a newborn 👶")
        elif age < 0:
            print("🚨 Invalid age detected.")
        elif age < 18:
            print("You are a minor 👦")
        elif age <= 60:
            print("You are an adult 🤵")
        else:
            print("You are a senior 🧓")

        print(f"After 5 years you will be {age + 5} years old 😄")
        print("Best of luck for your bright future ❤️")

except ValueError:
    print("🚨 Please enter your birth year in numbers only!")