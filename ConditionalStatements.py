# IF STATEMENT

age = 16

if age >= 18:
    print("Adult")

# IF - ELSE

age = 16
b= 20
if age >= 18:
    if b == 30:
        print("Adult")
else:
    print("Minor")


# IF - ELIF - ELSE

marks = 85

if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 50:
    print("Grade C")
else:
    print("Fail")

#------------------------
a = 10

if a > 5:
    print("Yes")
elif a < 5:
    print("No")
else:
    print("Equal")

# NESTED IF

age = 20

has_id = False

if age >= 18:
    if has_id:
        print("Entry allowed")

#1. ATM Withdrawal System

#Write a Python program that asks the user to enter their account balance and 
# withdrawal amount.

#Conditions:
#- The withdrawal amount must be greater than zero.
#- If the withdrawal amount exceeds the balance, display "Insufficient Balance".
#- If the withdrawal is valid, deduct the amount and display the remaining balance.
#- If the withdrawal amount is invalid, display an appropriate error message.



#2. Electricity Bill Calculator
#Write a Python program that accepts the number of electricity units consumed and calculates the bill using these rates:

#- Up to 100 units: ₹2 per unit
#- 101–200 units: ₹3 per unit
#- Above 200 units: ₹5 per unit

#Example: If the user consumes 150 units, calculate the bill at ₹3 per unit for all 150 units.