import random

WORDS = ("apple", "orange", "banana", "coconut", "pineapple")
HANGMAN_ART = {
    0: ("   ", "   ", "   "),
    1: (" o ", "   ", "   "),
    2: (" o ", " | ", "   "),
    3: ("  o ", " /| ", "   "),
    4: ("  o ", " /|\\ ", "   "),
    5: ("  o ", " /|\\ ", " / "),
    6: ("  o  ", " /|\\ ", " / \\ "),
}


def display_man(wrong_guesses: int) -> None:
    print("\n".join(HANGMAN_ART[wrong_guesses]))


def main() -> None:
    answer = random.choice(WORDS)
    hint = ["_"] * len(answer)
    guessed_letters: set[str] = set()
    wrong_guesses = 0

    while True:
        display_man(wrong_guesses)
        print(" ".join(hint))
        guess = input("Enter one letter: ").strip().lower()
        if len(guess) != 1 or not guess.isalpha():
            print("Invalid input.")
            continue
        if guess in guessed_letters:
            print("You already guessed that letter.")
            continue
        guessed_letters.add(guess)
        if guess in answer:
            for i, letter in enumerate(answer):
                if letter == guess:
                    hint[i] = guess
        else:
            wrong_guesses += 1
        if "_" not in hint:
            print(" ".join(answer))
            print("YOU WIN!")
            break
        if wrong_guesses >= max(HANGMAN_ART):
            display_man(wrong_guesses)
            print(f"The answer was: {answer}")
            print("YOU LOSE!")
            break


if __name__ == "__main__":
    main()
