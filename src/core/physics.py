"""Movement and collision rules; no UI, storage or audio dependencies."""
import math
import random
from config import (PADDLE_HEIGHT, PADDLE_WIDTH, TOP_BOUNDARY, BOTTOM_BOUNDARY,
                              SIDE_BOUNDARY, PC_SPEED, PC_DEAD_ZONE, BALL_RADIUS,
                              BALL_SPEED_X, BALL_SPEED_Y, SPEED_INCREASE)


def clamp_paddle(y):
    return max(BOTTOM_BOUNDARY + PADDLE_HEIGHT / 2,
               min(TOP_BOUNDARY - PADDLE_HEIGHT / 2, y))


def move_pc_paddle(paddle, ball, dt):
    target = ball.ycor() if ball.dx < 0 else 0
    difference = target - paddle.ycor()
    if abs(difference) > PC_DEAD_ZONE:
        movement = math.copysign(min(abs(difference), PC_SPEED * dt), difference)
        paddle.sety(clamp_paddle(paddle.ycor() + movement))


def reset_ball(ball):
    ball.goto(0, 0)
    ball.dx = -math.copysign(BALL_SPEED_X, ball.dx)
    ball.dy = random.choice([-BALL_SPEED_Y, BALL_SPEED_Y])


def accelerate(ball):
    ball.dx *= SPEED_INCREASE
    ball.dy *= SPEED_INCREASE


def move_ball(ball, left_pad, right_pad, dt, on_hit):
    # Small physics steps prevent most missed collisions as the ball speeds up.
    steps = max(1, math.ceil(math.hypot(ball.dx, ball.dy) * dt / 5))
    for _ in range(steps):
        previous_x = ball.xcor()
        ball.goto(previous_x + ball.dx * dt / steps,
                     ball.ycor() + ball.dy * dt / steps)
        if ball.ycor() > TOP_BOUNDARY - BALL_RADIUS:
            ball.sety(TOP_BOUNDARY - BALL_RADIUS)
            ball.dy = -abs(ball.dy)
        elif ball.ycor() < BOTTOM_BOUNDARY + BALL_RADIUS:
            ball.sety(BOTTOM_BOUNDARY + BALL_RADIUS)
            ball.dy = abs(ball.dy)

        right_edge = right_pad.xcor() - PADDLE_WIDTH / 2 - BALL_RADIUS
        left_edge = left_pad.xcor() + PADDLE_WIDTH / 2 + BALL_RADIUS
        if (ball.dx > 0 and previous_x <= right_edge <= ball.xcor()
                and abs(ball.ycor() - right_pad.ycor()) <= PADDLE_HEIGHT / 2 + BALL_RADIUS):
            ball.setx(right_edge)
            ball.dx = -abs(ball.dx)
            on_hit()
        elif (ball.dx < 0 and ball.xcor() <= left_edge <= previous_x
              and abs(ball.ycor() - left_pad.ycor()) <= PADDLE_HEIGHT / 2 + BALL_RADIUS):
            ball.setx(left_edge)
            ball.dx = abs(ball.dx)
            on_hit()

        if ball.xcor() > SIDE_BOUNDARY:
            return 'pc'
        if ball.xcor() < -SIDE_BOUNDARY:
            return 'you'
    return None
