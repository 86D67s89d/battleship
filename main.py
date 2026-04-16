import random

grid =[ ['.']*10 for i in range(10) ]

ships = []

onec_x = random.sample(range(9), 4)
onec_y = random.sample(range(9), 4)
onec_cords = [9,9,9,9]
for i in range(4):
    onec_cords[i] = [onec_x[i], onec_y[i]]
for cord in onec_cords:
    ships.append(cord)

twoc_x = random.sample(range(9), 3)
twoc_y = random.sample(range(9), 3)
twoc_cords = [9,9,9,9,9,9]
j = 0
for i in range(0, 6, 2):
    twoc_cords[i] = [twoc_x[j], twoc_y[j]]
    j += 1
j = 0
for i in range(1, 6, 2):
    coin = random.randint(0, 1)
    match coin:
        case 0:
            twoc_cords[i] = [twoc_x[j] + 1, twoc_y[j]]
        case 1:
            twoc_cords[i] = [twoc_x[j], twoc_y[j] + 1]
    j += 1
for cord in twoc_cords:
    ships.append(cord)

threec_x = random.sample(range(9), 2)
threec_y = random.sample(range(9), 2)
threec_cords = [9,9,9,9,9,9]
j = 0
coin = 0
for i in range(0, 6, 3):
    coin = random.randint(0, 1)
    threec_cords[i] = [threec_x[j], threec_y[j]]
    j += 1
j = 0
for i in range(1, 6, 3):
    match coin:
        case 0:
            threec_cords[i] = [threec_x[j] + 1, threec_y[j]]
        case 1:
            threec_cords[i] = [threec_x[j], threec_y[j] + 1]
    j += 1
j = 0
for i in range(2, 6, 3):
    match coin:
        case 0:
            threec_cords[i] = [threec_x[j] + 2, threec_y[j]]
        case 1:
            threec_cords[i] = [threec_x[j], threec_y[j] + 2]
    j += 1
for cord in threec_cords:
    ships.append(cord)

fourc_x = random.sample(range(9), 1)
fourc_y = random.sample(range(9), 1)
fourc_cords = [9,9,9,9]
coin = random.randint(0, 1)
for i in range(4):
    match coin:
        case 0:
            fourc_cords[i] = [fourc_x[0] + i, fourc_y[0]]
        case 1:
            fourc_cords[i] = [fourc_x[0], fourc_y[0] + i]
for cord in fourc_cords:
    ships.append(cord)

for row in grid:
    print(' '.join(row))

while True:
    hitx = int(input("Введите X:"))
    hity = int(input("Введите Y:"))
    hit = [hitx, hity]
    for ship in ships:
        if ship == hit:
            print("Попал")
            grid[hity][hitx] = 'X'
    for row in grid:
        print(' '.join(row))