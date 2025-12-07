import turtle
import math

# Setup screen
screen = turtle.Screen()
screen.bgcolor("black")
screen.title("Fast Animated Heart with Name")

# Setup turtle
pen = turtle.Turtle()
pen.color("red")
pen.speed(0)          # fastest drawing speed internally
pen.hideturtle()       # hide turtle during drawing to avoid slow motion

# Turn on partial animation
screen.tracer(50)      # update screen every 50 moves → smooth + fast

# Draw heart shape
for i in range(3000):
    t = i / 100
    # Left heart
    x = 16 * math.sin(t)**3
    y = 13 * math.cos(t) - 5 * math.cos(2*t) - 2 * math.cos(3*t) - math.cos(4*t)
    # Right heart
    x2 = 16 * math.sin(t + math.pi)**3
    y2 = 13 * math.cos(t + math.pi) - 5 * math.cos(2*(t + math.pi)) - 2 * math.cos(3*(t + math.pi)) - math.cos(4*(t + math.pi))

    pen.penup()
    pen.goto(x * 10, y * 10)
    pen.pendown()
    pen.goto(x2 * 10, y2 * 10)

    # Show turtle for animation
    if i % 20 == 0:     
        pen.showturtle()
        screen.update()
        pen.hideturtle()

# Draw name "Sievmay" under heart
pen.penup()
pen.goto(0, -250)          # adjust vertical position under heart
pen.color("white")
pen.write("My heart for u<3", align="center", font=("Arial", 40, "bold"))

# Final update
screen.update()
turtle.done()
