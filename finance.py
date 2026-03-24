'''
Level 1 - Python for Data Science.M01T07 – 
Capstone Project – 
Variables and Control Structures
In this project, you will create a Python program that calculates the amount of 
interest earned on an investment and the amount to be paid on a home loan (bond). 
The program will prompt the user to choose which calculation they want to perform 
and then ask for the relevant inputs to perform the calculation. 
The program will then output the result of the calculation to the user.
'''
import math

# get user input for calculator selection
# loop to ensure the user selects a valid calculator type and to allow the user 
# to perform multiple calculations without restarting the program to test values

while True:
    calculator = input("--------------------------------------------------------------\n" \
    "===================  FINANCE CALCULATORS  ====================\n" \
    "\n" \
    "Investment - to calculate the amount of interest you'll earn on \n" \
    "your investment.\n" \
    "Bond - to calculate the amount you'll have to pay on a home\n" \
    "loan.\n" \
    "---------------------------------------------------------------\n" \
    "Enter “investment” or “bond” from the menu above to proceed (“Q” to quit): ").upper()

    # if user wants to quit, break out of the loop
    if calculator == "Q":
        print("Thank you for using the Finance Calculators. Goodbye!")
        break

    # if investment calculator is selected, get user input for deposit amount, 
    # interest rate, and years of investment
    if calculator == "INVESTMENT":
        deposit = float(input("Please enter the amount of money you are depositing: ")) 
        interest_rate = float(input("Please enter the interest rate (as a percentage): ")) 
        years = int(input("Please enter the number of years you plan on investing: ")) 
        
        # loop to ensure the user selects a valid interest type
        while True:
            interest = input("Do you want simple or compound interest? ").upper() 
    
            # nested if statements to calculate the total amount based on the type of 
            # interest selected by the user
            if interest == "SIMPLE": 
                total_amount = deposit * (1 + (interest_rate / 100) * years) 
                print(f"The total amount after {years} years will be: {total_amount:.2f}") 
                break

            elif interest == "COMPOUND": 
                # added math.pow function to calculate the total amount for compound interest
                total_amount = deposit * math.pow((1 + (interest_rate / 100)), years)
                print(f"The total amount after {years} years will be: {total_amount:.2f}")
                break

            else: print("Invalid interest type. Please choose either 'simple' or 'compound'.") 

    # if bond calculator is selected, get user input for present value of the house, annual interest rate, and number of months to repay the bond
    elif calculator == "BOND": 
        present_value = float(input("Please enter the purchase value of the house: ")) 
        annual_interest_rate = float(input("Please enter the annual interest rate (as a percentage): ")) 
        months = int(input("Please enter the number of months you plan to take to repay the bond: ")) 
        
        monthly_payment = (annual_interest_rate / 100 / 12 * present_value) / (1 - math.pow((1 + annual_interest_rate / 100 / 12), -months))
                                                                                        
        print(f"The monthly payment will be: {monthly_payment:.2f}") 
        # break removed to allow the user to perform multiple calculations without 
        # restarting the program
    else:
        print("Invalid selection. Please choose either 'investment' or 'bond'.")
