def number_base_converter(number: str, from_base: int, to_base: int) -> str:

    if not (2 <= from_base <= 36) or not (2 <= to_base <= 36):
        return 'ERROR'
    try:
        decimal = int(number.upper(), from_base)
    except ValueError:
        return 'ERROR'

    digits = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    result = ''

    while decimal > 0:
        result = digits[decimal % to_base] + result
        decimal //= to_base
    return result or '0'


def main():
    print(number_base_converter("ff", 10, 16))


if __name__ == "__main__":
    main()
