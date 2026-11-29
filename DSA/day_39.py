#Spiral Matrix

def spiralOrder(matrix):
    result = []

    while matrix:
        # Left to right
        result += matrix.pop(0)

        # Top to bottom
        if matrix and matrix[0]:
            for row in matrix:
                result.append(row.pop())

        # Right to left
        if matrix:
            result += matrix.pop()[::-1]

        # Bottom to top
        if matrix and matrix[0]:
            for row in matrix[::-1]:
                result.append(row.pop(0))

    return result


matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print(spiralOrder(matrix))