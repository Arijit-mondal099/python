def chai_stall():
    print("What chai do you want to have?")
    order = yield # here yield asking for value and pose
    while True:
        print(f"Customer ordered the {order}")
        order = yield # again asking for value

customer = chai_stall()
next(customer) # open the stall

customer.send("lemon chai")
customer.send("ginger chai")
customer.send("masala chai")
