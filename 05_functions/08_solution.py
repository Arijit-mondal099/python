
def print_data(name, email):
    print(f"name: {name}, email: {email}")
    
def print_val(**kwargs):
    for key, val in kwargs.items():
        print(f"{key}: {val}")
        
    
print_val(name="arijit", email="arijitm717@gmail.com")
print_val(email="mondalpritam777888999@gmail.com", name="pritam")


