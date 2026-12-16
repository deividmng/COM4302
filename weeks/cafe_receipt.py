# 1. Get input from the user for the quantity of coffee and validate it (loop if negative or text).
# 2. Get input from the user for the quantity of sandwich and validate it (loop if negative or text).
# 3. Get the subtotal by multiplying each item’s price with its quantity.
# 4. Deduct 10% of the total from the subtotal.
# 5. Get the amount of bill after applying the discount.
# 6. Display the bill in proper format.
# thi sis the main funcion to ask and call the items
def cofe_bill():
    #? the price of the item 
    coffe_price = 1.50
    sandwih_price = 4.00
    
    #asking the user who many coffes 
    while True:
        try:
            coffe_item = int(input("Who many coffe do You want : "))
            if coffe_item >= 0:
                break
            print("Pleasse add one coffe.")
        except ValueError:
            print("eroor: add at lest one coffe")
            
# Solicitar cantidad de sándwiches validando que no sea negativa
# asking the user for who may sanwich wants 
    while True:
        try:
            sandwich = int(input("Who many sandwich do you want: "))
            if sandwich >= 0:
                break
            print("Pleasee and one sandwich on the menu")
        except ValueError:
            print("Try again") 

    # Cálculos
    total = (coffe_item * coffe_price) + (sandwich * sandwih_price)
    discount = total * 0.10
    bill_to_pay = total - discount
    
    
    # Mostrar resultados formateados a 2 decimales
    print("\n--- Bill ---")
    print(f"Total:  £{total:.2f}")
    print(f"discount: £{discount:.2f}")
    print(f"Total to pay with the discount:     £{bill_to_pay:.2f}")
    
cofe_bill()

