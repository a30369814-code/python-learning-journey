import random

OPTIONS = ("rock", "paper", "scissors")


def main() -> None:
    while True:
        player = input("Rock, paper, or scissors: ").strip().lower()
        if player not in OPTIONS:
            print("Invalid choice.")
            continue
        computer = random.choice(OPTIONS)
        print(f"Computer: {computer}")
        if player == computer:
            print("It's a tie!")
        elif (player, computer) in {("rock", "scissors"), ("paper", "rock"), ("scissors", "paper")}:
            print("You win!")
        else:
            print("You lose!")
        if input("Play again? (y/n): ").strip().lower() != "y":
            break


if __name__ == "__main__":
    main()
