# Import the necessary functions from the other Python files
from storage import load_records, save_records
from records import add_record, update_record, view_records
from reports import weekly_summary, show_alerts




# This function displays the main menu with all available options
def display_menu():
    print("\n===================================")
    print(" SUSTAINABILITY AND DIGITAL TRACKER")
    print("===================================")
    print("1. Add a user daily record")
    print("2. Update existing user record")
    print("3. View weekly summary")
    print("4. Show alerts")
    print("5. View  user records cheking for the ID")
    print("6. Save and exit")
    print("===================================")


# This is the main function where the whole program starts
def main():
    """THIS IS THE ENTRY POINT OF THE PROGRAM"""

    # First, will load all records that is have been safe before   
    records = load_records()

    print("Welcome to the Sustainability Tracker!")

    # Using the while loop on true until the user will decide what choice it will selected 
    while True:

        # Calling the fun display_menu will display the manu to show the diferent options 
        display_menu()

        # Ask the user to choose one of the menu options usuing .strip to delete the spaces 
        choice = input("Enter your choice (1-7): ").strip()

        # Checking what the user add on the var choice
        match choice:

            # If the user selects 1, allow them to add a new daily record and after will save the info 
            case "1":
                add_record(records)
                save_records(records)

            # If the user selects 2, allow them to update an existing record
            case "2":
                update_record(records)
                save_records(records)

            # If the user selects 3, display the weekly sustainability summary
            case "3":
                weekly_summary(records)

            # If the user selects 4, show alerts and recommendations
            case "4":
                show_alerts(records)

            # If the user selects 5, display all records for a selected user
            case "5":
                view_records(records)

            # If the user selects 6, save the data and close the application
            case "6":
                save_records(records)

                print("Thank you for using the application.")
                print("Goodbye!")
            
                # Stop the loop and finish the program
                break
            
            # If the user enters an option that is not available,
            # display an error message and show the menu again
            case _:
                print("This choice is not available. Please select 1-6.")


# Check if this file is being executed directly
# If it is, start the main application
if __name__ == "__main__":
    main()
