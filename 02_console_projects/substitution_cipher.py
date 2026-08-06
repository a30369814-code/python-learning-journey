"""A learning-only substitution cipher; not secure for sensitive information."""
import random
import string

CHARACTERS = list(" " + string.punctuation + string.digits + string.ascii_letters)


def generate_key() -> list[str]:
    key = CHARACTERS.copy()
    random.shuffle(key)
    return key


def encrypt(message: str, key: list[str]) -> str:
    return "".join(key[CHARACTERS.index(ch)] for ch in message)


def decrypt(message: str, key: list[str]) -> str:
    return "".join(CHARACTERS[key.index(ch)] for ch in message)


def main() -> None:
    key = generate_key()
    original = input("Message to encrypt: ")
    encrypted = encrypt(original, key)
    print(f"Encrypted: {encrypted}")
    print(f"Decrypted: {decrypt(encrypted, key)}")


if __name__ == "__main__":
    main()
