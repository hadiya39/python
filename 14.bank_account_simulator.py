# bank account simulator


balance = 0

while True:
    print("\n1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        amount = int(input("Enter amount to deposit: "))
        balance = balance + amount
        print("Amount deposited")

    elif choice == 2:
        amount = int(input("Enter amount to withdraw: "))

        if amount <= balance:
            balance = balance - amount
            print("Amount withdrawn")
        else:
            print("Insufficient balance")

    elif choice == 3:
        print("Current balance:", balance)

    elif choice == 4:
        print("Thank you")
        break

    else:
        print("Invalid choice")
