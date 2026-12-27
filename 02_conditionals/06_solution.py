# Problem: Choose a mode of transportation based on the distance (e.g., <3 km: Walk, 3-15 km: Bike, >15 km: Car).

distance = int(input("Enter distance for transportation: "))

if distance < 3:
    transportation = f"Walk is the best option for {distance}km transport"
elif distance < 15:
    transportation = f"Bike is the best option for {distance}km transport"
else:
    transportation = f"Car is the best option for {distance}lm transport"
    
print(transportation)
