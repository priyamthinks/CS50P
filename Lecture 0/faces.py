# Making Faces
# Official prompt: https://cs50.harvard.edu/python/psets/0/faces/
#
# Write a program that:
# - Defines a function called convert.
# - convert accepts a string and returns the same string with :) changed into
#   a smiling emoji and :( changed into a frowning emoji.
# - Leaves all other text unchanged.
# - Defines a main function that prompts the user, calls convert, and prints
#   the result.
# - Calls main at the bottom of the file.
#
# Example:
# Input:  Hello :)
# Output: Hello [smiling emoji]
#
# Write your code below.


def main():
    text = input()
    print(convert(text))


def convert(text):
    text = text.replace(":)", "🙂")
    text = text.replace(":(", "🙁")
    return text


main()
