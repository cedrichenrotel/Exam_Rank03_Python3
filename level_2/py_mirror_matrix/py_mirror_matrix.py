def mirror_matrix(matrix: list[list[int]]) -> list[list[int]]:
    return [row[::-1] for row in matrix]


def main():

    tab = mirror_matrix([[1, 2, 3], [4, 5, 6]])

    print(tab)


if __name__ == '__main__':
    main()
