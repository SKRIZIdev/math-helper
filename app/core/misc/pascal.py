def pascal_triangle(rows: int) -> list[list[int]]:
    if rows <= 0:
        raise ValueError("Число строк должно быть положительным")

    triangle: list[list[int]] = []

    for i in range(rows):
        row = [1] * (i + 1)
        for j in range(1, i):
            row[j] = triangle[i - 1][j - 1] + triangle[i - 1][j]
        triangle.append(row)

    return triangle
