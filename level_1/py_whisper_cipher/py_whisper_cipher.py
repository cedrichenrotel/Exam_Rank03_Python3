def whisper_cipher(text: str, shift: int) -> str:

    alphabet_lower = "abcdefghijklmnopqrstuvwxyz"
    alphabet_upper = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    result = ''

    for char in text:

        if char.islower():
            result += alphabet_lower[(alphabet_lower.index(char) + shift) % 26]

        elif char.isupper():
            result += alphabet_lower[(alphabet_upper.index(char) + shift) % 26]
        else:
            result += char
    return result


def main():
    print(whisper_cipher("xyz", 3))


if __name__ == "__main__":
    main()
