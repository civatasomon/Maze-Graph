import turtle
import only_maths

pen = turtle.Turtle()
deleter = turtle.Turtle()
pen.pensize(1)
pen.speed(0)
deleter.speed(0)
wn = turtle.Screen()
wn.bgcolor("white")
wn.tracer(1)

grid = only_maths.grid(20, 25)
middles = only_maths.middle_points(grid)
path = only_maths.path(middles)
deleted_edges = only_maths.pierced_edges(path, middles)

def draw_grid(grid):
    pen.pu()
    for i in grid:
        for j in i:
            pen.goto(j)
            pen.pd()
        pen.pu()
    pen.pu()
    for i in only_maths.transposed(grid):
            for j in i:
                pen.goto(j)
                pen.pd()
            pen.pu()

def delete_edges(edges):
    deleter.pu()
    deleter.pensize(1)
    deleter.color("white")
    deleter.goto(-750, 359)
    deleter.pd()
    deleter.right(90)
    deleter.forward(edges[0][1][1] * 2 - 2)
    deleter.left(90)
    for center in edges:
        deleter.goto(center[0])
        deleter.pd()
        deleter.forward(center[1][0] - 1)
        deleter.left(180)
        deleter.forward(center[1][0] * 2 - 2)
        deleter.left(180)
        deleter.forward(center[1][0] - 1)
        deleter.left(90)
        deleter.forward(center[1][1] - 1)
        deleter.left(180)
        deleter.forward(center[1][1] * 2 - 2)
        deleter.left(180)
        deleter.forward(center[1][1] - 1)
        deleter.left(270)
        deleter.pu()
    deleter.goto(750, -359)
    deleter.pd()
    deleter.left(90)
    deleter.forward(edges[0][1][1] * 2 - 2)

def draw_path(path):
    pen.pu()
    for pos in path:
        pen.goto(pos)
        pen.pd()


draw_grid(grid)
# pen.color("red")
# draw_grid(middles)
delete_edges(deleted_edges)
pen.speed(1)
pen.color("blue")
draw_path(path)

pen.hideturtle()
deleter.hideturtle()
wn.tracer(1)
turtle.done()