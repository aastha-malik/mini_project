#calculator_cli app
def show_menu():
    print("\n=== CALCULATOR CLI APP ===")
    print("1. Add ")
    print("2. SUBSTRACT")
    print("3. MULTIPLY")
    print("4. DIVIDE")

while True:
    show_menu()
    choice = input("Enter your choice (1-4): ")
    num1 = int(input("Enter your first number: "))
    num2 = int(input("Enter your second number: "))

    if choice == "1":
        print(f"Result: {num1} + {num2} = {num1 + num2} ")

    if choice == "2":
        print(f"Result: {num1} - {num2} = {num1 - num2} ")

    if choice == "3":
        print(f"Result: {num1} * {num2} = {num1 * num2} ")

    if choice == "4":
        print(f"Result: {num1} / {num2} = {num1 / num2} ")
