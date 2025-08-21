boardConfig = input()

rows, cols = 3 , 3

board = [[0 for _ in range(cols)] for _ in range(rows)]

index = 0

#put board into 2d array
for i in range(rows):
    for j in range(cols):
        board[i][j] = boardConfig[index]
        index += 1

#print board
for i in range(rows):
    for j in range(cols):
        print(board[i][j], end=" ")
    print('')