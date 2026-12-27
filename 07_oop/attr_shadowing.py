class Employee:
    name = "N/A"
    id = 10
    
arijit = Employee()

print(f"Before change: {arijit.name}") # N/A
arijit.name = "arijit"
print(f"After change: {arijit.name}") # "arijit"

del arijit.name
print(f"After delete name: {arijit.name}") # N/A

# We have delete the object name
# Now we are trying to access the name after delete the object name
# Here object showing the name attri to the class attri and output is 'N/A'

# Create a new object attri
arijit.email = "arijitm717@gmail.com"
print(f"Email {arijit.email}") # Email arijitm717@gmail.com

del arijit.email

print(f"Email {arijit.email}")
# Here we got AttributeError: 'Employee' object has no attribute 'email'
# Because we have created email attri for the 'arijit' object not in class 'Employee'
# After del the email attri
# When we are trying to access the email,
# Right new 'arijit' obj don't has the email attri
# So trying to shawing email attri from the 'Employee' class but 'Employee' class don't has email attri
# That's why we are getting the attri error
