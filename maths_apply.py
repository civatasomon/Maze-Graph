import turtle
import only_maths


def draw_grid(grid, deleted_edges):
    pen.pu()
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            if j == len(grid[i]) - 1:
                pen.goto(grid[i][-1])
                pen.pd()
            else:
                if (grid[i][j], grid[i][j+1]) in deleted_edges:
                    pen.goto(grid[i][j])
                    pen.pu()
                else:
                    pen.goto(grid[i][j])
                    pen.pd()
        pen.pu()
    pen.pu()
    t = only_maths.transposed(grid)
    for i in range(len(t)):
        for j in range(len(t[i])):
            if j == len(t[i]) - 1:
                pen.goto(t[i][-1])
                pen.pd()
            else:
                if (t[i][j], t[i][j+1]) in deleted_edges:
                    pen.goto(t[i][j])
                    pen.pu()
                else:
                    pen.goto(t[i][j])
                    pen.pd()
        pen.pu()

def sethead(pos1, pos2):
    if pos2[0] > pos1[0] and pos1[1] == pos2[1]:
        pen.seth(0)
    elif pos2[0] < pos1[0] and pos1[1] == pos2[1]:
        pen.seth(180)
    elif pos2[1] > pos1[1] and pos1[0] == pos2[0]:
        pen.seth(90)
    elif pos2[1] < pos1[1] and pos1[0] == pos2[0]:
        pen.seth(270)

def draw_path(path):
    pen.pu()
    for i in range(len(path)):
        if i > 0:
            wn.tracer(0)
            sethead(path[i - 1], path[i])
            wn.tracer(1)
        pen.goto(path[i])
        pen.pd()

if __name__ == "__main__":
    pen = turtle.Turtle()
    pen.pensize(1)
    pen.speed(0)
    wn = turtle.Screen()
    wn.setup(1560, 790)
    wn.tracer(0)

    grid = only_maths.grid(50, 50)
    middles = only_maths.middle_points(grid)
    path = only_maths.path(middles)
    else_paths = only_maths.other_paths(middles, path)
    deleted_edges = only_maths.pierced_edges(path, middles, grid, else_paths)

    draw_grid(grid, deleted_edges)
    pen.speed(1)
    pen.color("blue")
    draw_path(path)

    pen.hideturtle()
    wn.tracer(1)
    turtle.done()