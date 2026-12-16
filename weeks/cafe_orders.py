# cafe_orders.py - A simple café order program broken into small functions

# Menu prices that stay fixed while the program runs
PRICES = {"coffee": 2.50, "tea": 1.80, "sandwich": 4.00}

# 10% discount written as a decimal so it's easy to multiply
DISCOUNT_RATE = 0.10


# the main one will call on teh frist time where it run the program 
def main():
    # Holds everything the current customer has ordered, e.g. {"coffee": 2}
    #when the add_item will be call on the if stament
    order = {}

    while True:
        show_menu()
        
# def show_menu():
#     print("\n1. Add item  2. View order  3. Pay  4. Quit")
        # what ever will be  type will be in the var choice on 
        # on that way will be avaible to do the if  el else stament and will call the other funcion 
        choice = get_int("Choose an option (1-4): ", 1, 4)

        if choice == 1:
            add_item(order)
        elif choice == 2:
            view_order(order)
        elif choice == 3:
            checkout(order)
        elif choice == 4:
            print("Goodbye!")
            break

def show_menu():
    print("\n1. Add item  2. View order  3. Pay  4. Quit")

# option number 1
# choice number 1 will the value 1 on the funt add_item
def add_item(order):
    # Clean up spaces and case so "Coffee" or " tea " still matches
    item = input("Item (coffee/tea/sandwich): ").strip().lower()

    if item not in PRICES:
        print("Not on the menu")
        return  # Bail out early if it's not a valid menu item

    #* the fun get_int is the one it makes sure it won't be added more the 20
    # ? def get_int(prompt, low, high)
    qty = get_int("Choose an option (1-20): ", 1, 20)

    # Add onto what's already in the order, or start at 0 if this item is new
    order[item] = order.get(item, 0) + qty
    print(f"Added {qty} x {item}")

#* option number 2
def view_order(order):
    if not order:
        print("Your order is empty.")
        return

    print("\n--- Current Order ---")
    for item, qty in order.items():
        line_total = PRICES[item] * qty
        # :.2f keeps prices looking like money (e.g., 2.50 instead of 2.5)
        print(f"{item.capitalize()} x{qty}: £{line_total:.2f}")

    print(f"Subtotal: £{order_subtotal(order):.2f}")


# this is the one it have been in user for this funct  qty = get_int("Choose an option (1-20): ", 1, 20)
def get_int(prompt, low, high):
    
    # Starting the infinite loop until is will be adden all the items
    while True:
        try:
            
            # on the promt I have used the method int to tranfor the value on a number and reasing the value on the var value 
            value = int(input(prompt))


            #    In this if will make sure that the value 1 or 20 ar on the same range 
            if low <= value <= high:
                # returning the value "pussign away the value on thst way I will be avalible to use later"
                return value

        except ValueError:
    
            # in case in fail will keep looping using pass if I add break will stop the while on that way will be display the print below
            pass

        print(f"Please enter a whole number from {low} to {high}")











# this one is the pay one
# ~ option number 3
def checkout(order):
    # in case is not value inside the order
    if not order:
        print("Your order is empty. Nothing to pay.")
        return

    subtotal = order_subtotal(order)
    apply_discount = input("Apply 10% discount? (y/n): ").strip().lower()

    if apply_discount == "y":
        discount_amount = subtotal * DISCOUNT_RATE
        final_total = subtotal - discount_amount
        print(f"Subtotal: £{subtotal:.2f}")
        print(f"Discount ({int(DISCOUNT_RATE * 100)}%): -£{discount_amount:.2f}")
    else:
        final_total = subtotal

    print(f"Total to pay: £{final_total:.2f}")

    # Wipe the order clean for the next customer
    order.clear()




# Keeps main() from running accidentally if another file imports functions from here
if __name__ == "__main__":
    main()