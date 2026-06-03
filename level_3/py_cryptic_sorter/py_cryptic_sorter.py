def cryptic_sorter(strings: list[str]) -> list[str]:
    def count_v(s):
        count = 0

        for c in s.lower():
            if c in 'aeiou':
                count += 1
            return count

    def sort_key(s):
        return (len(s), s.lower(), count_v(s))

    return sorted(strings, key=sort_key)


def main():
    print(cryptic_sorter(["hello", "world", "hi", "test"]))


# if __name__ == "__main__":
#     main()
# def cryptic_sorter(strings: list[str]) -> list[str]:
#     count_vowels = lambda s: sum(map(lambda c: c in "aeiou", s.lower()))
#     return sorted(strings, key=lambda s: (len(s), s.lower(), count_vowels(s)))