import math

def cal_area_and_circumference(r):
    area = round(math.pi * (r ** 2), 2)
    circumference = round(2 * math.pi * r, 2)
    return area, circumference

area, circumference = cal_area_and_circumference(5)
print(area, circumference)
    