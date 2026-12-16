
# Import json to read and write data in JSON format
import json

# Import os to check if the file already exists
import os


# Name of the file where all daily records will be stored
FILE_NAME = "tracker_records.json"


# This function loads the previously saved records from the JSON file
def load_records():
    """Load records from the JSON file."""

    # First, check if the JSON file exists
    # If it does not exist, return an empty list
    if not os.path.exists(FILE_NAME):
        return []

    try:
        # Open the file in read mode to access the saved information
        with open(FILE_NAME, "r", encoding="utf-8") as file:

            # Read the JSON data and convert it into a Python object
            records = json.load(file)

        # Check that the loaded data is stored as a list
        if isinstance(records, list):
            return records

        # Display a warning if the file does not contain the expected format
        print("Warning: Invalid data format. Starting empty.")
        return []

    # Handle possible errors if the JSON file is damaged
    # or if Python cannot access the file
    except (json.JSONDecodeError, OSError):
        print("Warning: Could not load saved records.")
        return []


# This function saves all the records into the JSON file
def save_records(records):
    """Save records to a JSON file."""

    try:
        # Open the file in write mode to save the latest information
        with open(FILE_NAME, "w", encoding="utf-8") as file:

            # Convert the Python list into JSON format
            # The indent makes the file easier to read
            json.dump(records, file, indent=4)

        # Confirm that the records have been saved successfully
        print("Records saved successfully.")

    # Handle errors that may happen while trying to save the file
    except OSError:
        print("Error: Unable to save records.")
