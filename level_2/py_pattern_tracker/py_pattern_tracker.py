def pattern_tracker(text: str) -> int:

    total = 0

    for i in range(len(text) - 1):

        if text[i].isdigit() and text[i+1].isdigit():

            if (int(text[i]) + 1) == int(text[i + 1]):
                total += 1

    return total


def main():
    print(pattern_tracker("123"))


if __name__ == "__main__":
    main()
