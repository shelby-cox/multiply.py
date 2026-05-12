# Author: Shelby Cox
# GitHub username: shelby-cox
# Date: 05/12/26
# Description: Uses recursion and addition to multiply two positive integers without using multiplication.


def multiply(first_number, second_number):
    """
    Recursively multiplies two positive integers using
    repeated addition.
    """

    # Base case:
    # Any number multiplied by 1 is itself
    if second_number == 1:
        return first_number

    # Recursive case:
    # Add the first number to the result of multiplying
    # the first number by one less than the second number
    return first_number + multiply(first_number, second_number - 1)