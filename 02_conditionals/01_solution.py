# Classify a person's age group: Child (< 13), Teenager (13-19), Adult (20-59), Senior.

if (age := int(input("Enter your age: "))) <= 0 or age > 120:
    print("Oops provide a valid age")
elif age < 13:
    print("You are 'Child' Category")
elif age < 20:
    print("You are 'Teenager' Category")
elif age < 60:
    print("You are 'Adult' Category")
else:
    print("You are 'Senior' Category")
