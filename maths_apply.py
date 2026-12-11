import turtle
import only_maths

pen = turtle.Turtle()
pen.pensize(1)
pen.speed(0)
wn = turtle.Screen()
wn.bgcolor()
wn.tracer(0)

grid = only_maths.grid(25, 38)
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

def draw_path(path):
    pen.pu()
    for pos in path:
        pen.goto(pos)
        wn.tracer(1)
        pen.pd()



draw_grid(grid, deleted_edges)
pen.speed(1)
pen.color("blue")
draw_path(path)
pen.color("black")

pen.hideturtle()
wn.tracer(1)
turtle.done()