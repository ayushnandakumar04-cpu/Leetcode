#Rotate Image

def spiral(matrix):

    a=len(matrix)

    for i in range(a):
        for j in range(i+1,a):

            matrix[i][j],matrix[j][i]=matrix[j][i],matrix[i][j]

        return matrix

    for i in range(a):
        matrix[i].reverse()

matrix=[
    [1,2,3],
    [4,5,6],
    [7,8,9]
]
print(spiral(matrix))