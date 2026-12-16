
# Import the tools needed to work with dates and calculate the selected week
from datetime import datetime, timedelta

# Import the functions used to ask the user for information
from validation import get_text, get_date

# Import the sustainability methods used to calculate the results
from calculations import LOW_CARBON_MODES, calculate_impact, classify_day


# This function calculates and displays the sustainability results for one week
# This function calculates and displays the summary for a selected user
# Calculate and show a simple summary for one user
def weekly_summary(records):
    """Display basic totals, averages, and highest-impact day for a user."""

    # Ask for the user ID and find their records
    user_id = get_text("Enter user ID: ")
    selected = []
    for r in records:
        if r["user_id"] == user_id:
            selected.append(r)

    # Stop if the user has no records
    if len(selected) == 0:
        print("No records found.")
        return

    # Set counters to zero and pick the first record as highest impact
    screen = 0
    wellbeing = 0
    low_carbon = 0
    actions = 0
    highest = selected[0]

    # Add up the values from each record
    for r in selected:
        screen = screen + r["screen_time"]
        wellbeing = wellbeing + r["wellbeing"]

        if r["travel_mode"] in LOW_CARBON_MODES:
            low_carbon = low_carbon + 1
        if r["recycling"]:
            actions = actions + 1
        if r["energy_saving"]:
            actions = actions + 1
        if calculate_impact(r) > calculate_impact(highest):
            highest = r

    # Print the summary results
    total = len(selected)
    print("\n--- SUMMARY ---")
    print("Total screen time:", round(screen, 2), "hrs")
    print("Average screen time:", round(screen / total, 2), "hrs")
    print("Low-carbon days:", low_carbon)
    print("Sustainable actions:", actions)
    print("Average wellbeing:", round(wellbeing / total, 2), "/5")
    print("Highest-impact day:", highest["date"])

    # Show the classification of each day
    for r in selected:
        print(r["date"], "-", classify_day(r))


# This function checks a user's records and shows helpful alerts
def show_alerts(records):
    """Check a user's records and display simple wellbeing and sustainability alerts."""

    # Ask for the user ID we want to check
    user_id = get_text("Enter user ID: ")

    # Create an empty list to store records that belong to this user
    user_records = []

    # Go through all saved records and keep only the ones for this user ID
    for record in records:
        if record["user_id"] == user_id:
            user_records.append(record)

    # Stop the function early if this user has no saved records
    if len(user_records) == 0:
        print("No records found for this user.")
        return

    # Print the section header before showing any alerts
    print("\n--- Alerts and Recommendations ---")

    # Keep a counter of how many alerts we find
    alerts = 0

    # Check each record of the user for habits that could be improved
    for record in user_records:

        # Alert if screen time is more than 8 hours in a day
        if record["screen_time"] > 8:
            print(record["date"], ": Consider taking regular screen breaks, read a book or go to walk for a bit.")
            alerts = alerts + 1

        # Alert if the user drove a car for more than 0 miles
        if record["travel_mode"] == "car" and record["miles"] > 0:
            print(record["date"], ": Consider walking, cycling or public transport.")
            alerts = alerts + 1

        # Alert if recycling was not done on that day
        if record["recycling"] == False:
            print(record["date"], ": Consider recycling suitable materials.")
            alerts = alerts + 1

        # Alert if the wellbeing rating is 2 or lower
        if record["wellbeing"] <= 2:
            print(record["date"], ": Consider taking a break or ask for a support.")
            alerts = alerts + 1

    # Show a positive message if no alerts were triggered
    if alerts == 0:
        print("No alerts. Keep up your positive habits!")



