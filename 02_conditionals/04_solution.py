# Problem: Determine if a fruit is ripe, overripe, or unripe based on its color. (e.g., Banana: Green - Unripe, Yellow - Ripe, Brown - Overripe)

fruit = "banana"
color = "Green"

if fruit == "mango":
    if color == "Green":
        print("Unripe")
    elif color == "Yellow":
        print("Ripe")
    elif color == "Brown":
        print("Overripe")
    else:
        print("Invalid ripe color")
else:
    print("I don't have info about this fruit")

# walrus operator
val = 13

if remainder := val % 5:
    print("Not divided by 5")    

print(remainder)
