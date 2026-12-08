import turtle
import random


mazer = turtle.Turtle()
mazer.seth(0)

mazer_pos = []
mazer_pos.append(mazer.pos())

def cango(direction):
    if direction[0] > -755 and direction[0] < 755 and direction[1] < 400 and direction[1] > -400:
        if direction in mazer_pos:
            print("stop")
            return False
        else:
            print("go")
            return True

i = 0
errcnt = 0
dx = 50
vertices = 10
while i < vertices - 1:
    direction = random.choice([(mazer_pos[-1][0] + dx, mazer_pos[-1][1]), (mazer_pos[-1][0], mazer_pos[-1][1] + dx), (mazer_pos[-1][0] - dx, mazer_pos[-1][1]), (mazer_pos[-1][0], mazer_pos[-1][1] - dx)])
    # direction = random.choice([(mazer.xcor() + 50, mazer.ycor()), (mazer.xcor(), mazer.ycor() + 50), (mazer.xcor() - 50, mazer.ycor()), (mazer.xcor(), mazer.ycor() - 50)])
    if cango(direction):
        errcnt = 0
        # mazer.goto(direction)
        i += 1
        mazer_pos.append(direction)
    else:
        errcnt += 1
        if errcnt == 25:
            mazer_pos.clear()
            mazer_pos.append((0,0))
            mazer.home()
            i = 0
            errcnt = 0

ord = 0
for pos in mazer_pos:
    print(ord, pos)
    ord += 1

for pos in mazer_pos:
    turtle.tracer(0)
    mazer.goto(pos)
    mazer.circle(2)







turtle.tracer(10)
turtle.done()