



def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Undefined (cannot divide by zero)"
    else:
        return x / y

def calculator():
    print("Select operation:")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")

    while True:
        choice = input("Enter choice(1/2/3/4): ")

        if choice in ['1', '2', '3', '4']:
            try:
                x = float(input("Enter the first number: "))
                y = float(input("Enter the second number: "))

                if choice == '1':
                    print(f"Result: {add(x, y)}")
                elif choice == '2':
                    print(f"Result: {subtract(x, y)}")
                elif choice == '3':
                    print(f"Result: {multiply(x, y)}")
                elif choice == '4':
                    print(f"Result: {divide(x, y)}")
            except ValueError:
                print("Invalid input. Please enter numeric values.")
        else:
            print("Invalid choice. Please choose a valid operation.")

        next_calculation = input("Do you want to perform another calculation? (yes/no): ")
        if next_calculation.lower() != 'yes':
            break

if __name__ == "__main__":
    calculator()
    
    
    
    
    
    
    
