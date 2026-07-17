# Tip Calculator
# Official prompt: https://cs50.harvard.edu/python/psets/0/tip/
#
# Complete this file by implementing two functions:
# - dollars_to_float(d): accepts a string like $50.00, removes the dollar sign,
#   and returns the number as a float.
# - percent_to_float(p): accepts a string like 15%, removes the percent sign,
#   and returns the percentage as a decimal float, such as 0.15.
#
# Assume the user enters values in the expected formats.
#
# Starter structure:
# def main():
#     dollars = dollars_to_float(input("How much was the meal? "))
#     percent = percent_to_float(input("What percentage would you like to tip? "))
#     tip = dollars * percent
#     print(f"Leave ${tip:.2f}")
#
#
# def dollars_to_float(d):
#     # TODO
#     pass
#
#
# def percent_to_float(p):
#     # TODO
#     pass
#
#
# main()
#
# Write your code below.

def main():
    dollars = dollars_to_float(input("How much was the meal? "))
    percent = percent_to_float(input("What percentage would you like to tip? "))
    tip = dollars * percent
    print(f"Leave ${tip:.2f}")


def dollars_to_float(d):
    return float(d[1:])


def percent_to_float(p):
    return float(p[:-1]) / 100


main()
