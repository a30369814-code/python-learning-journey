import random


def main() -> None:
    lowest, highest = 1, 100
    answer = random.randint(lowest, highest)
    guesses = 0
    print(f"Guess a number between {lowest} and {highest}.")

    while True:
        raw = input("Your guess: ").strip()
        if not raw.isdigit():
            print("Please enter a whole number.")
            continue
        guess = int(raw)
        if not lowest <= guess <= highest:
            print("That number is outside the allowed range.")
            continue
        guesses += 1
        if guess < answer:
            print("Too low.")
        elif guess > answer:
            print("Too high.")
        else:
            print(f"Correct! You needed {guesses} attempt(s).")
            break


if __name__ == "__main__":
    main()
