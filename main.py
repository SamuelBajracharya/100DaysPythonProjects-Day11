from exceptional_calculator import exceptional_calculator


def generate_menu():
    print("Welcome to the Basic Calculator!")
    print("Select an operation:")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Power")
    print("6. Exit Program.")


def main():
    while True:
        generate_menu()
        choice = input("Enter your choice (1-6): ")
        if choice == "6":
            break
        num1 = float(input("Enter the first number: "))
        num2 = float(input("Enter the second number: "))
        result = exceptional_calculator(choice, num1, num2)

        print(f"The result is: {result}")


if __name__ == "__main__":
    main()
