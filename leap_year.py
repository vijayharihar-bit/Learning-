def is_leap_year(year):
    # A year is a leap year if it is divisible by 4,
    # but not divisible by 100, unless it is also divisible by 400.
    if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
        return True
    return False

# Check if the current year is a leap year
if __name__ == '__main__':
    current_year = 2026
    if is_leap_year(current_year):
        print(f'{current_year} is a leap year.')
    else:
        print(f'{current_year} is not a leap year.')