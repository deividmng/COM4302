# These are the transport methods that are considered
# more environmentally friendly
LOW_CARBON_MODES = [
    "walking",
    "cycling",
    "public transport"
]

# This function calculates the sustainability score for one day
def calculate_score(record):

    # Start with a score of zero 
    score = 0

    # Give 2 points if the user chooses a low-carbon transport method
    if record["travel_mode"] in LOW_CARBON_MODES:
        score += 2

    # Give 1 point if the user recycled that day
    if record["recycling"]:
        score += 1

    # Give 1 point if the user saved energy
    if record["energy_saving"]:
        score += 1

    # Give 1 point if the user spent 4 hours or less on screens
    if record["screen_time"] <= 4:
        score += 1

    # Remove 1 point if the user spent more than 8 hours on screens
    elif record["screen_time"] > 8:
        score -= 1

    # Return the final sustainability score
    return score


# This function decides how to classify the users day
# depending on the score they received
def classify_day(record):

    # Calculate the sustainability score for the selected record
    score = calculate_score(record)

    # If the score is 4 or higher, it is considered a Green Day
    if score >= 4:
        return "Green Day"

    # If the score is between 2 and 3, it has a moderate impact
    elif score >= 2:
        return "Moderate Impact"

    # If the score is lower than 2, it is considered a High Impact day
    else:
        return "High Impact"


# ?TRAVEL_MODES = [
#     "walking",
#     "cycling",
#     "public transport",
#     "car"
# ]

# Calculate a simple daily impact value for one record
def calculate_impact(record):
    """Calculate a daily impact score using 2 points per car mile (0 for other modes) plus screen time hours."""

    # Set the travel multiplier to 2 for car trips, or 0 for other modes
    if record["travel_mode"] == "car":
        travel_factor = 2
    else:
        travel_factor = 0

    # Multiply distance by the travel factor
    travel_impact = record["miles"] * travel_factor

    # Add screen time hours to get the total impact value
    total_impact = travel_impact + record["screen_time"]

    # Return the final calculated value
    return total_impact
