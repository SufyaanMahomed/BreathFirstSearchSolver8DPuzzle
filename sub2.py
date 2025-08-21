boardConfig = input()

posOfSpace = boardConfig.find('#')
availableMoves = []

#Check up
if(posOfSpace >= 3):
    availableMoves.append("UP")

#check down
if(posOfSpace <= 5):
    availableMoves.append("DOWN")

#check left
if(posOfSpace >= 1 and posOfSpace % 3 != 0):
    availableMoves.append("LEFT")

#check right
if(posOfSpace <= 7 and (posOfSpace + 1) % 3 != 0):
    availableMoves.append("RIGHT")

for move in availableMoves:
    print(move)