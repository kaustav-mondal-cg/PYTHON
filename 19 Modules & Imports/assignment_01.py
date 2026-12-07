#1 What is a Python module?

# A Python module is a file containing Python definitions and statements. The file name is the module name with the suffix .py appended. Modules can define functions, classes, and variables, and can also include runnable code.


#2 Why do we use modules in Python?

# We use modules in Python to organize code into manageable sections, promote code reusability, and avoid redundancy. Modules allow us to separate functionality into different files, making it easier to maintain and understand the code. They also enable us to import and use existing libraries, which can save time and effort in development.


#3 What is the difference between import math and from math import sqrt?

# The difference between "import math" and "from math import sqrt" lies in how the functions and variables from the module are accessed.


#4 What is the purpose of the as keyword?

# The "as" keyword in Python is used to create an alias for a module or a function. This allows you to refer to the module or function with a different name, which can be useful for shortening long module names or avoiding naming conflicts. For example, "import numpy as np" allows you to use "np" instead of "numpy" when calling functions from the NumPy library.


#5 Name five standard library modules.

# Five standard library modules in Python are:
# 1. os - Provides functions for interacting with the operating system.
# 2. sys - Provides access to system-specific parameters and functions.
# 3. math - Provides mathematical functions and constants.
# 4. datetime - Provides classes for manipulating dates and times.
# 5. random - Provides functions for generating random numbers and performing random operations.


#6 Write a program using the math module to calculate the square root of a number.

# number = 16
# square_root = math.hypot(number, 0)
# print(f"The square root of {number} is {square_root}")


#7 Write a program that generates a random number between 1 and 100.

# import random
# random_number = random.randint(1, 100)


#8 Create a custom module named greetings.py containing a function that accepts a name and prints a welcome message. Import and use it in another file.


#9 Create a module named operations.py containing functions for addition, subtraction, multiplication, and division. Import and use these functions in main.py.


#10 Explain the purpose of if __name__ == "__main__" with an example.

# The purpose of "if __name__ == "__main__":" is to ensure that certain code is only executed when the Python file is run directly as the main program, and not when it is imported as a module into another file.