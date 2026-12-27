cal_cube = lambda n: n ** 3 

print(cal_cube(3))

products = ["mobile", "headphone", "tablet", "tv", "laptop", "tablet"]

filtered_products = filter(lambda prod: prod != "tablet", products)

print(filtered_products.__next__())
print(filtered_products.__next__())
print(filtered_products.__next__())

