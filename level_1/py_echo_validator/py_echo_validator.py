def echo_validator(text: str) -> bool:

    cleaned = ''.join(filter(str.isalpha, text.lower()))

    return bool(cleaned) and cleaned == cleaned[::-1]


def main():
    print(echo_validator("racecar"))


if __name__ == "__main__":
    main()
