def string_permutation_checker(s1: str, s2: str) -> bool:
    return sorted(s1) == sorted(s2)


def main():
    print(string_permutation_checker("a gentleman", "elegant man"))


if __name__ == "__main__":
    main()
