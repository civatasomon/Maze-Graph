import turtle
import only_maths

pen = turtle.Turtle()
# deleter = turtle.Turtle()
pen.pensize(1)
# deleter.speed(1)
pen.speed(6)
wn = turtle.Screen()
wn.bgcolor()
wn.tracer(1)

grid = only_maths.grid(2, 3)
middles = only_maths.middle_points(grid)
path = only_maths.path(middles)
other_paths = only_maths.other_paths(middles, path)
deleted_edges = only_maths.pierced_edges(path, middles, grid, other_paths)

def draw_grid(grid, deleted_edges):
    pen.pu()
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            if j == len(grid[i]) - 1:
                pen.goto(grid[i][-1])
                pen.pd()
            else:
                if [grid[i][j], grid[i][j+1]] in deleted_edges:
                    pen.goto(grid[i][j])
                    pen.pd()
                    pen.color("white")
                    pen.goto(grid[i][j+1])
                    pen.color("black")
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
                if [t[i][j], t[i][j+1]] in deleted_edges:
                    pen.goto(t[i][j])
                    pen.goto(pen.xcor(), pen.ycor() - 1)
                    pen.pd()
                    pen.color("white")
                    pen.goto(t[i][j+1])
                    pen.color("black")
                else:
                    pen.goto(t[i][j])
                    pen.pd()
        pen.pu()
    # for i in grid:
    #     for j in i:
    #         pen.goto(j)
    #         pen.pd()
    #     pen.pu()
    # pen.pu()
    # for i in only_maths.transposed(grid):
    #         for j in i:
    #             pen.goto(j)
    #             pen.pd()
    #         pen.pu()

# def delete_edges(edges):
#     deleter.pu()
#     deleter.pensize(1)
#     deleter.color("white")
#     deleter.goto(-750, 359)
#     deleter.pd()
#     deleter.right(90)
#     deleter.forward(edges[0][1][1] * 2 - 2)
#     deleter.left(90)
#     for center in edges:
#         deleter.goto(center[0])
#         deleter.pd()
#         deleter.forward(center[1][0] - 1)
#         deleter.left(180)
#         deleter.forward(center[1][0] * 2 - 2)
#         deleter.left(180)
#         deleter.forward(center[1][0] - 1)
#         deleter.left(90)
#         deleter.forward(center[1][1] - 1)
#         deleter.left(180)
#         deleter.forward(center[1][1] * 2 - 2)
#         deleter.left(180)
#         deleter.forward(center[1][1] - 1)
#         deleter.left(270)
#         deleter.pu()
#     deleter.goto(750, -359)
#     deleter.pd()
#     deleter.left(90)
#     deleter.forward(edges[0][1][1] * 2 - 2)

def draw_path(path):
    pen.pu()
    for pos in path:
        pen.goto(pos)
        wn.tracer(1)
        pen.pd()



draw_grid(grid, deleted_edges)
# pen.color("red")
# draw_grid(middles)
# delete_edges(deleted_edges)
# pen.speed(1)
pen.color("blue")
draw_path(path)
pen.color("black")

pen.hideturtle()
# deleter.hideturtle()
wn.tracer(1)
turtle.done()