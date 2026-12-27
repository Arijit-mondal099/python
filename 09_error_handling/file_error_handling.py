file = open("youtube.txt", "w")

# We have to handle error and close file after working with file
try:
    file.write("hello")
finally:
    file.close()

# New systax we don't need to worry about handle errors and close
with open("youtube.txt", "w") as file:
    file.write("hello world")
