# Problem: Determine if a year is a leap year. (Leap years are divisible by 4, but not by 100 unless also divisible by 400).

year = 1999
is_leap_year = False

if year % 400 == 0:
    is_leap_year = True
if year % 100 != 0:
    is_leap_year = False
if year % 4 == 0:
    is_leap_year = True

print(is_leap_year)
