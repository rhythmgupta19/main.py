 # python docstrings are the literals that are appear right after the definition of a function, method, class, or module.
# A docstring is a multi-line string used to document what your code does. It’s like leaving a note to yourself or the next poor soul who reads your code.

# It goes inside triple quotes (""") and is placed:

# At the top of the file (module-level)

# Inside functions, classes, and methods
def add(a, b):
    """
    Adds two numbers together.

    Parameters:
    a (int): The first number.
    b (int): The second number.

    Returns:
    int: The sum of a and b.
    """
    return a + b

  
"""
main.py
Author: Rhythm
Date: 2025-06-14

This script performs basic math operations.
"""

def add(a, b):
    """
    Adds two numbers.

    Parameters:
    a (int or float): First number
    b (int or float): Second number

    Returns:
    int or float: Sum of a and b
    """
    return a + b

def subtract(a, b):
    """
    Subtracts the second number from the first.

    Parameters:
    a (int or float): First number
    b (int or float): Second number

    Returns:
    int or float: Difference of a and b
    """
    return a - b

def main():
    """
    The main function to run the script.
    """
    x = 10
    y = 5

    print("Addition:", add(x, y))
    print("Subtraction:", subtract(x, y))

# This ensures the main() function runs only when this file is executed directly
if __name__ == "__main__":
    main()


#function docstring- Google style
def multiply(x, y):
    """
    Multiply two numbers.

    Args:
        x (int or float): First number.
        y (int or float): Second number.

    Returns:
        int or float: The product of x and y.
    """
    return x * y


#CLASS WITH METHOD DOCSTRING
class Calculator:
    """
    A simple calculator class for basic operations.
    """

    def add(self, a, b):
        """
        Add two numbers.

        Args:
            a (int): First number.
            b (int): Second number.

        Returns:
            int: Sum of a and b.
        """
        return a + b

    def divide(self, a, b):
        """
        Divide a by b.

        Args:
            a (int): Numerator.
            b (int): Denominator.

        Returns:
            float: Result of division.

        Raises:
            ValueError: If b is zero.
        """
        if b == 0:
            raise ValueError("Cannot divide by zero.")
        return a / b
