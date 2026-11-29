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

#Valid Sudoku

def valid(sudoku):

    for i in range(9):
        row=[]
        col=[]

        for j in range(9):
            if sudoku[i][j]!=".":
                if sudoku[i][j] in row:
                    return False
                row.append(sudoku[i][j])

        for j in range(9):
            if sudoku[i][j]!=".":
                if sudoku[i][j] in col:
                    return False
                col.append(sudoku[i][j])

    for r in range(0,9,3):
        for c in range(0,9,3):
            box=[]

            for i in range(r,r+3):
                for j in range(c,c+3):
                    if sudoku[i][j]!=".":
                        if sudoku[i][j] in box:
                            return False
                        box.append(sudoku[i][j])
    return True

sudoku=[
    
    ["5","3",".",".","7",".",".",".","."],
    ["6",".",".","1","9","5",".",".","."],
    [".","9","8",".",".",".",".","6","."],
    ["8",".",".",".","6",".",".",".","3"],
    ["4",".",".","8",".","3",".",".","1"],
    ["7",".",".",".","2",".",".",".","6"],
    [".","6",".",".",".",".","2","8","."],
    [".",".",".","4","1","9",".",".","5"],
    [".",".",".",".","8",".",".","7","9"]

]

print(valid(sudoku))