# Problem: Recommend a type of pet food based on the pet's species and age. (e.g., Dog: <2 years - Puppy food, Cat: >5 years - Senior cat food).

pet = "dog"
age = 10

if pet == "dog":
    if age < 2:
        print("Puppy food")
    else:
        print("Senior dog food")
elif pet == "cat":
    if age > 5:
        print("Senior cat food")
    else:
        print("Pusy food")
else:
    print(f"I don't have info about pat {pet}!")
