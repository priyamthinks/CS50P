# Einstein
# Official prompt: https://cs50.harvard.edu/python/psets/0/einstein/
#
# Write a program that:
# - Prompts the user for mass as an integer in kilograms.
# - Uses E = mc^2 to calculate the equivalent energy in Joules.
# - Uses 300000000 meters per second as the speed of light.
# - Prints the result as an integer.
#
# Example:
# Input:  1
# Output: 90000000000000000
#
# Write your code below.

m=int(input("Enter mass in kilograms: "))
c=300000000
E=m*c**2
print(int(E))