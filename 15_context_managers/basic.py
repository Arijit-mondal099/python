# A context manager is an object that manages resources automatically by handling setup and cleanup operations.
# In Python, context managers are commonly used with the 'with' statement.

file = open("example.txt", "r")
file.read()
file.close()

# Here we open a file manually
# Read file data
# Close the file manually
# The problem is there an exception occurs before file close then file might be remain open (memory leak)

# The solution is context manager

with open("example.txt", "r") as file:
    content = file.read()

# Breack it down

# 1. Context manager is created and open the file and return file object
# 2. Python call the file object __enter__() method
# 3. Executes the block
# 4. Exit the context, Python call the file object __exit__() method
