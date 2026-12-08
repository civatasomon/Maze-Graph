import random

def grid(row, column):
    grid_coords = []
    dx = 1500/column
    dy = 720/row
    for j in range(row + 1):
        row_of_cords = []
        for i in range(column + 1):
            row_of_cords += [(-750 + dx * i , 360 - dy * j)]
        grid_coords += [row_of_cords]
        del(row_of_cords)
    return grid_coords

def middle_points(grid):
    middles = []
    for i in range(len(grid) - 1):
        row_of_cords = []
        for j in range(len(grid[0]) - 1):
            row_of_cords += [((grid[i][j][0] + grid[i + 1][j + 1][0])/2 , (grid[i][j][1] + grid[i + 1][j + 1][1])/2 )]
        middles += [row_of_cords]
        del(row_of_cords)
    return middles

def transposed(layout):
    return [list(column) for column in zip(*layout)]

def cango(direction, all_pos):
    if direction[0] > -750 and direction[0] < 750 and direction[1] < 360 and direction[1] > -360:
        if direction in all_pos:
            return False
        else:
            return True


def path(middles):
    first_pos = middles[0][0]
    last_pos = middles[-1][-1]
    all_pos = []
    all_pos.append((first_pos))
    dx = 1500/len(middles[0])
    dy = 720/len(middles)
    errcnt = 0
    while all_pos[-1] != last_pos:
        x = all_pos[-1][0]
        y = all_pos[-1][1]
        direction = random.choice([
                                    (x + dx, y),
                                    (x - dx, y),
                                    (x, y + dy),
                                    (x, y - dy)])      
        if cango(direction, all_pos):
            errcnt = 0
            all_pos.append((direction))
        else:
            errcnt += 1
            if errcnt == 4:
                all_pos.clear()
                all_pos.append(first_pos)
                errcnt = 0
    return all_pos

def pierced_edges(path, middles):
    dx = 1500/len(middles[0])
    dy = 720/len(middles)
    edge_deletes = []
    for i in range(len(path) - 1):
        edge_deletes.append(((((path[i][0] + path[i+1][0])/2), ((path[i][1] + path[i+1][1])/2)), (dx / 2 , dy / 2)))
    return edge_deletes



# grid = grid(2,3)
# middles = middle_points(grid)
# path = path(middles)

# print(path)

# print(pierced_edges(path))