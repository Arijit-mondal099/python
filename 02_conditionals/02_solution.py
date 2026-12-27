# Problem: Movie tickets are priced based on age: $12 for adults (18 and over), $8 for children. Everyone gets a $2 discount on Wednesday.

today = "Wednesday"

ticket_price = 12 if (age := int(input("Enter your age: "))) >= 18 else 8
discount_price = ticket_price if today != "Wednesday" else ticket_price - 2

print(discount_price)

"""
if age <= 0 or age > 120:
    print("Oops please provide a valid age")
elif age < 18:
    if today == 'Wednesday':
        print("$8 ticket price and you got $2 descount")
    else:
        print("$8 ticket price")
else:
    if today == 'Wednesday':
        print("$12 ticket price and you got $2 descount")
    else:
        print("$8 ticket price")
"""
