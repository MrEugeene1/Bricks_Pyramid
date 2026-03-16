numberOfBricks = int(input("Enter the number of bricks: "))
height = 0
layer = 1
while numberOfBricks >= layer:
    numberOfBricks -= layer
    height += 1
    layer += 1
print("The height of the pyramid is", height)