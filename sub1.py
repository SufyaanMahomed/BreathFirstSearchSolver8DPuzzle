board = input()
action = input()

posOfSpace = board.find('#')

board = list(board)

#if action is up move # 3 spaces back 
if (action == "UP" and posOfSpace >= 3):
    tmp = board[posOfSpace - 3]
    board[posOfSpace - 3] = '#'
    board[posOfSpace] = tmp

#if action is down move # 3 spaces forward
if (action == "DOWN" and posOfSpace <= 5):
    tmp = board[posOfSpace + 3]
    board[posOfSpace + 3] = '#'
    board[posOfSpace] = tmp

#if action is Left move # 1 space left
if (action == "LEFT" and posOfSpace >= 1):
    tmp = board[posOfSpace - 1]
    board[posOfSpace - 1] = '#'
    board[posOfSpace] = tmp

# action is right move # 1 space right
if (action == "RIGHT" and posOfSpace <= 7):
    tmp = board[posOfSpace + 1]
    board[posOfSpace + 1] = '#'
    board[posOfSpace] = tmp
    

print("".join(board))