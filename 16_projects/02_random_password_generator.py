import random
import string

def generate_password():
    pass_length = int(input("Enter password length: "))
    include_upper = input("Include uppercase characters (y/n): ").strip().lower()
    include_special = input("Include special characters (y/n): ").strip().lower()
    include_digit = input("Include digiy (y/n): ").strip().lower()
    
    if pass_length < 4:
        print("Password must be 4 characters long!")
        
    lower = string.ascii_lowercase
    upper = string.ascii_uppercase if include_upper == "y" else ""
    special = string.punctuation if include_special == "y" else ""
    digit = string.digits if include_digit == "y" else ""
    
    password = []
    if include_upper == "y":
        password.append(random.choice(upper))
    if include_special == "y":
        password.append(random.choice(special))
    if include_digit == "y":
        password.append(random.choice(digit))
    
    remaing_length = pass_length - len(password)
    
    for _ in range(remaing_length):
        if include_digit == "y" and include_special == "y" and include_upper == "y":
            password.append(random.choice(lower + upper + special + digit))
        elif include_upper == "y" and include_digit == "y":
            password.append(random.choice(lower + upper + digit))
        elif include_upper == "y" and include_special == "y":
            password.append(random.choice(lower + upper + special))
        elif include_special == "y" and  include_digit == "y":
            password.append(random.choice(lower + special + digit))
        elif include_upper == "y":
            password.append(random.choice(lower + upper))
        elif include_digit == "y":
            password.append(random.choice(lower + digit))
        elif include_special == "y":
            password.append(random.choice(lower + special))
        else:
            password.append(random.choice(lower))
        
    random.shuffle(password)
    password_str = "".join(password)
    return password_str

def main():
    password = generate_password()
    print(f">> {password}")

if __name__ == "__main__":
    main()
