# # asking the user for the number 
# m1 = float(input("Enter m1: "))
# m2 = float(input("Enter m2: "))
# m3 = float(input("Enter m3: "))

# # calculate the number ans also the av
# total = m1 + m2 + m3
# average = total / 3

# # show the result 
# print(f"Total: {total}")
# print(f"Average: {average}")



# #  Exercise 4: Daily energy cost
# # 1 asking the user for the who many unit it have been used today
# #2 asing the value in two var unit and price 
# unit = float(input(" Electricity used today (kWh): "))
# price = float(input("Enter price per kWh (£): "))

# # the sent of price it will chage
# charge = 0.60
# energy_cost = unit * price
# total_cost = energy_cost + charge

# print(f"You have to pay in total: £{total_cost:.2f}")


# # Exercise 5
# #Asing the te mark to the value student 
# student_mark= float(input("Tell me your mark: "))

# #calling the el if stament 
# if student_mark < 0 or student_mark > 100:
#     print("Remenber it can not be lest that 0 or mas that 100")
# else:
    
#     if student_mark >= 40:
#         print("You have pass ")
#     else:
#         print("You have Fail ")




# Exercide 7  
# 1 import random on tha way 
#2 create a var with the value yes 
#3 create a while loop to ask the user if it want to it the user write down yes the while loop became true 
#3 creaste the var socre whit the value  = 0 and round on 5 
#4 crete a while and if the user say yes the while will became on true 
#5 create the if stament if ne nmber is equal score will and +1
#6 display the score 



# import random

# play_again = "yes"

# while play_again == "yes":
#     score = 0
#     round_num = 1
    
#     # Bucle while para las 5 rondas en lugar de un for
#     while round_num <= 5:
#         numero = random.randint(1, 10)
#         guess = int(input(f"Ronda {round_num} - Adivina un número (1 al 10): "))
        
#         if guess == numero:
#             score = score + 1
#             print("¡Correcto!")
#         else:
#             print(f"Era el {numero}")
            
#         round_num = round_num + 1
        
#     print(f"Puntuación final: {score}/5")
#     play_again = input("¿Quieres jugar de nuevo? (yes/no): ")

# Validation for units used
# while True:
#     try:
#         units = float(input("Units used (kWh): "))
#         if units < 0:
#             print("Error: Units used cannot be negative. Try again.")
#             continue
#         break
#     except ValueError:
#         print("Error: Please enter a valid number.")

# Validation for unit price
# while True:
#     try:
#         unit_price = float(input("Price per kWh (£): "))
#         if unit_price < 0:
#             print("Error: Price per kWh cannot be negative. Try again.")
#             continue
#         break
#     except ValueError:
#         print("Error: Please enter a valid number.")

# # Final calculation
# cost = (units * unit_price) + 0.60
# print(f"Daily cost: £{cost:.2f}")



#asking the user for the price as float 
# price = float(input("Price (£): "))
# #making the discount 
# discount = price * 10 / 100

# final = price - discount 
# print(f"You pay: £{final:.2f}")
k = 14
m = 4
k = 10
print(m + k)

a = 5
print(a + 2)
a = a + 3
print(a + 2)

a = 'Hello'
b = len(a)
c = a.lower()
print(b, c)

p = 4
q = 3 + 2 * p
r = q % 4
s = (p + 4) // 3
print(r, s)