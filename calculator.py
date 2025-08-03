# --- Simple Calculator Program ---
# This program takes two numbers and a mathematical operation from the user
# and then performs the calculation. It includes error handling for invalid
# input and division by zero.

def calculator():
    """
    A simple calculator function that performs basic arithmetic operations.
    It prompts the user for two numbers and an operation.
    """
    print("Welcome to the simple Python calculator!")
    print("Available operations: +, -, *, /")
    
    while True:
        try:
            # Get the first number from the user.
            num1_input = input("Enter the first number (or 'q' to quit): ")
            if num1_input.lower() == 'q':
                print("Exiting calculator. Goodbye!")
                break
            num1 = float(num1_input)

            # Get the second number from the user.
            num2_input = input("Enter the second number: ")
            num2 = float(num2_input)

            # Get the operation from the user.
            operation = input("Enter the operation (+, -, *, /): ")

            # Perform the calculation based on the user's input.
            if operation == '+':
                result = num1 + num2
            elif operation == '-':
                result = num1 - num2
            elif operation == '*':
                result = num1 * num2
            elif operation == '/':
                # Handle division by zero.
                if num2 == 0:
                    print("Error: Cannot divide by zero.")
                    continue
                result = num1 / num2
            else:
                # Handle invalid operation input.
                print("Invalid operation. Please use +, -, *, or /")
                continue

            # Print the final result.
            print(f"Result: {num1} {operation} {num2} = {result}")

        except ValueError:
            # Handle cases where the user enters non-numeric input for the numbers.
            print("Invalid input. Please enter a valid number.")
        except Exception as e:
            # A general catch-all for any other unexpected errors.
            print(f"An unexpected error occurred: {e}")
        
        print("-" * 20)  # Separator for the next calculation

if __name__ == "__main__":
    calculator()
