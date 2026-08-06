"""Educational terminal game using virtual points only; no real money."""
import random

SYMBOLS = ["🍒", "🍉", "🍋", "🔔", "⭐"]
MULTIPLIERS = {"🍒": 3, "🍉": 4, "🍋": 5, "🔔": 10, "⭐": 20}


def spin_row() -> list[str]:
    return [random.choice(SYMBOLS) for _ in range(3)]


def payout(row: list[str], bet: int) -> int:
    return bet * MULTIPLIERS[row[0]] if len(set(row)) == 1 else 0


def main() -> None:
    balance = 100
    print("Python Slots — virtual points only")
    while balance > 0:
        print(f"Balance: {balance} points")
        raw = input("Bet amount (or q to quit): ").strip().lower()
        if raw == "q":
            break
        if not raw.isdigit():
            print("Enter a valid whole number.")
            continue
        bet = int(raw)
        if bet <= 0 or bet > balance:
            print("Bet must be above zero and within your balance.")
            continue
        balance -= bet
        row = spin_row()
        print(" | ".join(row))
        won = payout(row, bet)
        balance += won
        print(f"You won {won} point(s)." if won else "No match this round.")
    print(f"Final balance: {balance} points")


if __name__ == "__main__":
    main()
