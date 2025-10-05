# Mini Age Calculator 🧮

name = input("Enter your name: ")
age = int(input("Enter your age: "))

age_in_months = age * 12
age_in_days = age * 365

print(f"\nHi {name}! 👋")
print(f"You are {age} years old.")
print(f"That's around {age_in_months} months or {age_in_days} days!")
