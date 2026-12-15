"""Create Space Pong's image-based paddles and asteroid."""

import turtle

from config import (
    BASE_DIR,
    PADDLE_WIDTH,
    PADDLE_HEIGHT,
    PADDLE_X,
    BALL_RADIUS,
    BALL_SPEED_X,
    BALL_SPEED_Y
)

from src.graphics.sprites import (
    create_paddle,
    create_asteroid
)

SPRITES_DIR = BASE_DIR / 'assets' / 'sprites'

PADDLE_SPRITE = SPRITES_DIR / 'paddle.gif'
ASTEROID_SPRITE = SPRITES_DIR / 'asteroid.gif'


def make_turtle(sprite, x, y):
    obj = turtle.Turtle(shape=str(sprite))
    obj.speed(0)
    obj.penup()
    obj.goto(x, y)

    return obj


def create_entities():
    screen = turtle.Screen()

    SPRITES_DIR.mkdir(parents=True, exist_ok=True)

    # Generate pixel-art sprites
    create_paddle(
        PADDLE_SPRITE,
        (PADDLE_WIDTH, PADDLE_HEIGHT)
    )

    create_asteroid(
        ASTEROID_SPRITE,
        (BALL_RADIUS * 2, BALL_RADIUS * 2)
    )

    # Register image shapes
    screen.register_shape(str(PADDLE_SPRITE))
    screen.register_shape(str(ASTEROID_SPRITE))

    # Create game objects
    left = make_turtle(PADDLE_SPRITE, -PADDLE_X, 0)
    right = make_turtle(PADDLE_SPRITE, PADDLE_X, 0)
    ball = make_turtle(ASTEROID_SPRITE, 0, 0)

    ball.dx = BALL_SPEED_X
    ball.dy = BALL_SPEED_Y

    return left, right, ball