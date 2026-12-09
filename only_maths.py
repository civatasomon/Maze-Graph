import random

def closest(value, options):
    best = min(abs(value - o) for o in options)
    return random.choice([o for o in options if abs(value - o) == best])


def grid(row, column):
    acceptable_rows = [1,2,3,4,5,6,8,9,10,12,15,16,18,20,24,30,32,36,40,45,48]
    acceptable_columns = [1,2,3,4,5,6,8,10,12,15,16,20,24,25,30,32,40,48,50]
    row = closest(row, acceptable_rows)
    column = closest(column, acceptable_columns)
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
    else:
        return False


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

def other_path(middles, path):
    dx = 1500/len(middles[0])
    dy = 720/len(middles)
    remaining_pos = []
    for row in middles:
        for middle_pos in row:
            if not middle_pos in path:
                remaining_pos.append(middle_pos)
    return remaining_pos

def pierced_edges(path, middles, grid):
    dx = 1500/len(middles[0])
    dy = 720/len(middles)
    first_edge = [(grid[0][0]) , (grid[1][0])]
    last_edge = [(grid[-2][-1]), (grid[-1][-1])]
    edge_deletes = []
    edge_deletes.append(first_edge)
    edge_deletes.append(last_edge)
    for i in range(len(path) - 1):
        if path[i][0] == path[i+1][0]:
            edge_deletes.append([(path[i][0] - dx/2, (path[i][1] + path[i+1][1])/2) , (path[i][0] + dx/2, (path[i][1] + path[i+1][1])/2)])
        if path[i][1] == path[i+1][1]:
            edge_deletes.append([((path[i][0] + path[i+1][0])/2, path[i][1] + dy/2 ) , ((path[i][0] + path[i+1][0])/2, path[i][1] - dy/2 )])
    return edge_deletes



# g = grid(3, 1)
# # for row: 1,2,3,4,5,6,8,9,10,12,15,16,18,20,24,30,32,36,40,45,48
# # for column: 1,2,3,4,5,6,8,10,12,15,16,20,24,25,30,32,40,45,48,50
# middles = middle_points(g)
# p = path(middles)
# remaining = other_path(middles, p)
# edges = pierced_edges(p, middles, g)

# # print("Middle Points", middles)
# # print("\n\n")
# print("Deleted Edges", edges)
# print("\n")
# print(g)
# print("\n")
# # print("Path", p)
# # print("\n\n")
# # print("Untouched Middle Points", remaining)
# print(transposed(g))



