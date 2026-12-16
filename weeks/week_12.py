def area(width, height):
    """Return the area of a rectangle."""
    #* calling the the 2 parrm and reasing on the var result 
    result = width * height
    # returnig the resul on that way the range of the scope " meaning the var will live outside on the fucntion"
    return result

# calling the fun and passing the two arg 4 and 3 will be 12 
room = area(4, 3)
print("Area:", room)


# Part	In your code
# Function name	area
# Parameters	width, height
# Docstring	"""Return the area of a rectangle."""
# Return value	result (which equals width * height, so 12 for this call)
# The call	area(4, 3)
# Arguments	4, 3









#? Execise 2
def add_print(a, b):
    print(a + b)


def add_return(a, b):
    return a + b


x = add_print(6, 4)
y = add_return(6, 4)

print("x is", x)
print("y is", y)
print(add_return(2, 3) * 10)





def add(a, b):
    """Return the sum of a and b."""
    return a + b


def subtract(a, b):
    """Return the difference between a and b."""
    return a - b


def multiply(a, b):
    """Return the product of a and b."""
    return a * b


def divide(a, b):
    """Return a divided by b, or None if b is zero."""
    if b == 0:
        print("Cannot divide by zero")
        return None
    return a / b


print("Add:", add(6, 4))
print("Subtract:", subtract(6, 4))
print("Multiply:", multiply(6, 4))
print("Divide:", divide(6, 4))
print("Divide by zero:", divide(6, 0))


#? Exercise 3: Validation function
# Write is_valid_mark(mark) that returns True for 0–100 and False otherwise. Test with −1, 0, 100 and 101

def is_valid_mark(mark):
    """Return True if mark is between 0 and 100 inclusive, else False."""
    return 0 <= mark <= 100


print("-1:", is_valid_mark(-1))
print("0:", is_valid_mark(0))
print("100:", is_valid_mark(100))
print("101:", is_valid_mark(101))


#? Exercise 4: Automatic tests
# Write assert tests for your Exercise 2 and 3 functions, including boundaries. Deliberately break one function: what
# happens

def add(a, b):
    """Return the sum of a and b."""
    return a + b


def subtract(a, b):
    """Return the difference between a and b."""
    return a - b


def multiply(a, b):
    """Return the product of a and b."""
    return a * b


def divide(a, b):
    """Return a divided by b, or None if b is zero."""
    if b == 0:
        print("Cannot divide by zero")
        return None
    return a / b


def is_valid_mark(mark):
    """Return True if mark is between 0 and 100 inclusive, else False."""
    return 0 <= mark <= 100


# --- Exercise 2 tests (including zero / boundary cases) ---
#! rmb ASSERT IS A PRIVETE WORD 
assert add(6, 4) == 10
assert add(0, 0) == 0
assert add(-3, 3) == 0

assert subtract(6, 4) == 2
assert subtract(0, 5) == -5
assert subtract(4, 4) == 0

assert multiply(6, 4) == 24
assert multiply(6, 0) == 0
assert multiply(0, 0) == 0

assert divide(6, 4) == 1.5
assert divide(0, 4) == 0.0
assert divide(6, 0) is None

# --- Exercise 3 tests (including boundaries: -1, 0, 100, 101) ---
assert is_valid_mark(-1) is False
assert is_valid_mark(0) is True
assert is_valid_mark(100) is True
assert is_valid_mark(101) is False

print("All assertions passed!")




#? Exercise 5: Scope and modules

"""Reusable helper functions for validated integer input and averages."""


def get_int(prompt="Enter an integer: ", min_val=None, max_val=None):
    """Prompt until a valid integer within [min_val, max_val] is entered."""
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
        except ValueError:
            print("Please enter a valid whole number.")
            continue

        if min_val is not None and value < min_val:
            print(f"Enter a number greater than or equal to {min_val}.")
            continue

        if max_val is not None and value > max_val:
            print(f"Enter a number less than or equal to {max_val}.")
            continue

        return value


def average(values):
    """Return the arithmetic mean of a non-empty sequence of numbers."""
    if not values:
        raise ValueError("Cannot calculate average of an empty sequence.")
    return sum(values) / len(values)




