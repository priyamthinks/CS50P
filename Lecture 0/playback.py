# Playback Speed
# Official prompt: https://cs50.harvard.edu/python/psets/0/playback/
#
# Write a program that:
# - Prompts the user for input.
# - Prints the same text, but replaces every space with three periods: ...
#
# Example:
# Input:  This is CS50
# Output: This...is...CS50
#
# Write your code below.

print("Hello, please enter a string:")
user_input = input()
output = user_input.replace(" ", "...")
print(output)