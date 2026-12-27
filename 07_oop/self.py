"""
'self' is a reference to the current object.
When you call a method on an object, Python needs to know which object you're talking about.
self is how the method knows.
"""

class Dog:
    def __init__(self, name):
        self.name = name  # Store data on THIS dog
    
    def speak(self):
        print(f"{self.name} barks")  # Use THIS dog's name

buddy = Dog("Buddy")
buddy.speak()  # Python automatically passes buddy as `self`

# When you call buddy.speak(), Python translates it to:
Dog.speak(buddy)  # Explicitly pass buddy as the first argument
# That first argument becomes self inside the method.
