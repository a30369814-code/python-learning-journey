def show_balance(balance: float) -> None:
    print(f"Current balance: ${balance:.2f}")


def read_positive_amount(prompt: str) -> float:
    try:
        amount = float(input(prompt))
    except ValueError:
        print("Please enter a valid number.")
        return 0.0
    if amount <= 0:
        print("Amount must be greater than zero.")
        return 0.0
    return amount


def main() -> None:
    balance = 0.0
    while True:
        print("\n1. Show balance\n2. Deposit\n3. Withdraw\n4. Exit")
        choice = input("Choose 1-4: ").strip()
        if choice == "1":
            show_balance(balance)
        elif choice == "2":
            balance += read_positive_amount("Deposit amount: $")
        elif choice == "3":
            amount = read_positive_amount("Withdrawal amount: $")
            if amount > balance:
                print("Insufficient funds.")
            else:
                balance -= amount
        elif choice == "4":
            print("Thank you. Have a nice day!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
