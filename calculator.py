# Simple Calculator Program
# This program performs basic arithmetic operations: addition, subtraction,
# multiplication, division, and modulus.

# Addition function
def add(num1,num2):
    return num1 + num2

# Subtraction function
def subtract(num1,num2):
    return num1 - num2

# Multiplication function
def multiply(num1,num2):
    return num1 * num2

# Division function
def divide(num1, num2):
    if num2 == 0:
        raise ZeroDivisionError("Division by zero is not allowed.")
    return num1 / num2

# Modulus function
def module(num1, num2):
    return num1 % num2

# Menu function to display options
def menu():
    print("\n Welcome to the Calculator Program")
    print("Select operation:")
    print("1. Add (+)") 
    print("2. Subtract (-)")
    print("3. Multiply (*)")
    print("4. Divide (/)")
    print("5. Module (%)")
    print("6. Exit")

# Main function to run the calculator
def main():  
    
    # Loop to continuously show the menu until the user decides to exit
    while True:
        menu()
        
        # Get user choice
        choice = input("Enter choice (1/2/3/4/5/6): ")
        
        if choice in ['1', '2', '3', '4', '5']:
            
            # Get user input for numbers
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
            
            # Perform the chosen operation
            if choice == '1':
                print(f"{num1} + {num2} = {add(num1, num2)}")
            elif choice == '2':
                print(f"{num1} - {num2} = {subtract(num1, num2)}")
            elif choice == '3':
                print(f"{num1} * {num2} = {multiply(num1, num2)}")
            elif choice == '4':
                try:
                    print(f"{num1} / {num2} = {divide(num1, num2)}")
                except ZeroDivisionError as e:
                    print(e)
            elif choice == '5':
                print(f"{num1} % {num2} = {module(num1, num2)}")
                
        # Exit the program
        elif choice == '6':
            print("Exiting the calculator program. Thank you!")
            break
        
        # Handle invalid input
        else:
            print("Invalid input. Please enter a number between 1 and 6.")

# Run the main function
main()
