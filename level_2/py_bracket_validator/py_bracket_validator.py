def bracket_validator(s: str) -> bool:
    stock = []
    pair = {
        ')': '(',
        '}': '{',
        ']': '['
    }

    for char in s:
        if char in "{[(":
            stock.append(char)
        elif char in ")]}":
            if not stock or stock[-1] != pair[char]:
                return False
            stock.pop()
    return len(stock) == 0


def main():
    print(bracket_validator("([]}"))


if __name__ == "__main__":
    main()
