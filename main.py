import time
from turtle import Screen
from paddle import Paddle
from ball import Ball
from scoreboard import Scoreboard

# 1. Create the screen
screen = Screen()
screen.setup(width=800, height=600)
screen.bgcolor("black")
screen.title("Pong")

screen.tracer(0)
# 2. Create and move a paddle
r_paddle = Paddle((350, 0))
# 3. Create another paddle
l_paddle = Paddle((-350, 0))
ball = Ball()

scoreboard = Scoreboard()

screen.listen()
screen.onkey(r_paddle.up, "Up")
screen.onkey(r_paddle.down, "Down")

screen.onkey(l_paddle.up, "w")
screen.onkey(l_paddle.down, "s")


game_is_on = True
while game_is_on:
    time.sleep(ball.ball_speed)
    screen.update()
    # 4. Create the ball and make it move
    ball.move()

    # 5.Detect collision with wall
    if ball.ycor() > 280 or ball.ycor() < -280:
        # need to bounce
        ball.bounce_y()

    # 6.Detect collision with both paddles
    if ball.distance(r_paddle) < 50 and ball.xcor() > 320 or ball.distance(l_paddle) < 50 and ball.xcor() < -320:
        ball.bounce_x()

    # 7.Detect when the ball goes out the bounds
    # Right paddle misses the ball
    if ball.xcor() > 380:
        ball.restart()
        # 8. Keep Score
        scoreboard.l_point()
    # Left paddle misses the ball
    if ball.xcor() < -380:
        ball.restart()
        # 8. Keep Score ...
        scoreboard.r_point()

screen.exitonclick()