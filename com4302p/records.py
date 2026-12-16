
from validation import get_text, get_date, get_number, get_yes_no
from calculations import classify_day, calculate_score
from datetime import datetime, timedelta


TRAVEL_MODES = [
    "walking",
    "cycling",
    "public transport",
    "car"
]


def collect_record():
    """Collect and validate daily information."""

    print("\n--- Enter Daily Record ---")

    user_id = get_text("User ID: ")
    name = get_text("Name: ")
    record_date = get_date("Date (YYYY-MM-DD): ")

    print("\nTravel modes:")

    for mode in TRAVEL_MODES:
        print("-", mode.title())

    while True:
        travel_mode = input("Select travel mode: ").strip().lower()

        if travel_mode in TRAVEL_MODES:
            break

        print("Please select a listed travel mode.")

    miles = get_number("Estimated travel miles: ", 0, 1000)

    screen_time = get_number(
        "Daily screen time (hours): ", 0, 24
    )

    recycling = get_yes_no(
        "Did you recycle today? (yes/no): "
    )

    energy_saving = get_yes_no(
        "Did you save energy today? (yes/no): "
    )

    wellbeing = get_number(
        "Who do you feel today 1 to 5 ' 1 really bad and 5 Really good (1-5): ", 1, 5
    )

    wellbeing_note = input(
        "Wellbeing note (optional): "
    ).strip()

    return {
        "user_id": user_id,
        "name": name,
        "date": record_date,
        "travel_mode": travel_mode,
        "miles": miles,
        "screen_time": screen_time,
        "recycling": recycling,
        "energy_saving": energy_saving,
        "wellbeing": wellbeing,
        "wellbeing_note": wellbeing_note
    }


def add_record(records):
    """Add a new daily record."""

    record = collect_record()

    for existing in records:
        if (
            existing["user_id"] == record["user_id"]
            and existing["date"] == record["date"]
        ):
            print("A record already exists for this user and date.")
            print("Use the update option instead.")
            return

    records.append(record)

    print("\nRecord added successfully.")
    print("Classification:", classify_day(record))


def update_record(records):
    """Update an existing user's record using only the user ID."""

    # Ask for a non-empty user ID to locate the record
    user_id = get_text("Enter user ID: ")

    # Search through all saved records for a matching user ID
    for record in records:
        if record["user_id"] == user_id:
            # Show which record was found before asking for new values
            print(f"Record found for {record['name']} ({record['date']}). Enter the updated values:")

            # Display available transport options
            print("\nTravel modes:")
            for mode in TRAVEL_MODES:
                print("-", mode.title())

            # Keep asking until the user picks a valid travel mode
            while True:
                travel_mode = input("Select travel mode: ").strip().lower()
                if travel_mode in TRAVEL_MODES:
                    break
                print("Please select a listed travel mode.")

            # Update each field directly on the matched record dictionary
            record["travel_mode"] = travel_mode
            record["miles"] = get_number("Estimated travel miles: ", 0, 1000)
            record["screen_time"] = get_number("Daily screen time (hours): ", 0, 8)
            record["recycling"] = get_yes_no("Did you recycle today? (yes/no): ")
            record["energy_saving"] = get_yes_no("Did you save energy today? (yes/no): ")
            record["wellbeing"] = get_number("Wellbeing rating (1-5): ", 1, 5)
            record["wellbeing_note"] = input("Wellbeing note (optional): ").strip()

            # Confirm the update and exit the function early
            print("Record updated successfully.")
            return

    # Inform the user if no record matches the entered ID
    print("No matching record found.")

# This function shows all saved records for one user
def view_records(records):
    """Display saved records for a selected user using simple loops."""

    # Ask for the user ID whose records we want to see
    user_id = get_text("Enter user ID: ")

    # Create an empty list to store matching records
    matching = []

    # Check every record in the list and save the ones that match the user ID
    for record in records:
        if record["user_id"] == user_id:
            matching.append(record)

    # Stop the function early if no records matched this user ID
    if len(matching) == 0:
        print("No records found.")
        return

    # Print the details for each matching record one by one
    for record in matching:
        print("\nDate:", record["date"])
        print("Name:", record["name"])
        print("Travel:", record["travel_mode"])
        print("Miles:", record["miles"])
        print("Screen time:", record["screen_time"])
        print("Recycling:", record["recycling"])
        print("Energy saving:", record["energy_saving"])
        print("Wellbeing:", record["wellbeing"], "/5")
        print("Note:", record["wellbeing_note"])

        # Calculate and print the daily score and classification
        print("Score:", calculate_score(record))
        print("Classification:", classify_day(record))
