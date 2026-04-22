while True:
    print("\n=== Calculator ===")

    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))

    print("1.Add 2.Subtract 3.Multiply 4.Divide")
    choice = input("Choose: ")

    if choice == '1':
        print("Result:", a + b)
    elif choice == '2':
        print("Result:", a - b)
    elif choice == '3':
        print("Result:", a * b)
    elif choice == '4':
        print("Result:", a / b if b != 0 else "Cannot divide by zero")
    else:
        print("Invalid choice")

    again = input("Do you want to continue? (y/n): ")
    if again.lower() != 'y':
        break