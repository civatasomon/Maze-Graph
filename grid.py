import turtle
import only_maths

grid = turtle.Turtle()
wn = turtle.Screen()
wn.bgcolor("white")
wn.tracer(0)

row = 27
column = 27 
dx = 1500/column
dy = 720/row

def draw_a_grid(row_number, column_number): # for the large screen
    grid.pu()
    grid.goto(-750,360)
    dx = 1500/column_number
    dy = 720/row_number
    for i in range(row_number + 1):
        grid.pu()
        for j in range(column_number):
            grid.pd()
            grid.forward(dx)
        grid.pu()
        grid.goto(grid.xcor() - column_number * dx, grid.ycor() - dy)
    grid.goto(-750,360)
    grid.seth(270)
    for i in range(column_number + 1):
        grid.pu()
        for j in range(row_number):
            grid.pd()
            grid.forward(dy)
        grid.pu()
        grid.goto(grid.xcor() + dx, grid.ycor() + row_number * dy)


# draw_a_grid(row_number=row,column_number=column)

layout = only_maths.middle_points(only_maths.grid(2,3))

draw_a_grid(len(layout), len(layout[0]))

wn.tracer(1)
turtle.done()