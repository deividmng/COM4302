# Import the module datetime to validate the date 
from datetime import datetime


#* This fiel will be call on records.py decide to create the file validation on that way will be easy to read 


# This function asks the user to enter some text
# and makes sure that the answer is not empty

def get_text(prompt):
    """Get non-empty text from the user."""

    # Keep asking until the user enters something
    while True:
        value = input(prompt).strip()

        # If the user has entered text, return the answer
        if value:
            return value

        # Display a message if the answer is empty
        print("This field cannot be empty.")


# This function checks that the date entered by the user is valid
# and follows the YYYY-MM-DD format
def get_date(prompt):
    """Validate dates using YYYY-MM-DD."""

    # Keep asking until a valid date is entered
    while True:
        value = input(prompt).strip()

        try:
            # Try to convert the entered text into a date
            datetime.strptime(value, "%Y-%m-%d")

            # If the date is valid, return it
            return value

        # If the date format is incorrect, ask the user again
        except ValueError:
            print("Invalid date. Use YYYY-MM-DD.")


# This function asks the user for a number
# and checks that it is within the allowed range
def get_number(prompt, minimum, maximum):
    """Validate numeric input within a range."""

    # Keep asking until the user enters an acceptable number
    while True:
        try:
            # Convert the user's answer into a number
            value = float(input(prompt))

            # Check if the number is between the minimum and maximum values
            if minimum <= value <= maximum:
                return value

            # Explain which range of values is allowed
            print(f"Enter a value between {minimum} and {maximum}.")

        # Handle cases where the user enters text instead of a number
        except ValueError:
            print("Please enter a valid number.")


# This function asks the user a question that requires a yes or no answer
def get_yes_no(prompt):
    """Accept yes or no responses."""

    # Keep asking until the user enters an accepted answer
    while True:
        # Convert the answer to lowercase to make it easier to compare using lower inn case the user add a capital letter 
        answer = input(prompt).strip().lower()

        # If the answer is yes or y, return True
        if answer in ["yes", "y"]:
            return True

        # If the answer is no or n, return False
        if answer in ["no", "n"]:
            return False

        # Ask again if the answer is not recognised
        print("Please enter yes or no.")
