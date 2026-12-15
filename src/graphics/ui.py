"""Screen, background, scoreboard, start and game-over overlays."""
import turtle
import tkinter

from PIL import Image, ImageOps, ImageEnhance

from config import (
    WIDTH,
    HEIGHT,
    BACKGROUND_BRIGHTNESS,
    WIN_SCORE,
    NEBULA_IMAGE,
    BACKGROUND_IMAGE
)

BUTTON = (-115, 64, 115, 108)


def create_screen():
    screen = turtle.Screen()
    screen.title('Space Pong')
    screen.setup(WIDTH, HEIGHT)
    screen.bgcolor('black')
    screen.tracer(0)
    load_background(screen)
    return screen


def load_background(screen):
    try:
        if NEBULA_IMAGE.is_file():
            with Image.open(NEBULA_IMAGE) as img:
                img = ImageOps.fit(
                    img.convert('RGB'),
                    (WIDTH, HEIGHT),
                    method=Image.Resampling.LANCZOS
                )

                img = ImageEnhance.Brightness(img).enhance(
                    BACKGROUND_BRIGHTNESS
                )

                img.save(BACKGROUND_IMAGE, format='GIF')

        if BACKGROUND_IMAGE.is_file():
            screen.bgpic(str(BACKGROUND_IMAGE))
        else:
            print('Background image not found.')

    except (
        OSError,
        ValueError,
        turtle.TurtleGraphicsError,
        tkinter.TclError,
        AttributeError
    ) as error:
        print('Background setup:', error)


class UI:
    def __init__(self, canvas):
        self.canvas = canvas
        self.sketch = turtle.Turtle(visible=False)
        self.sketch.speed(0)
        self.sketch.penup()
        self.sketch.color('white')
        self.blink_item = None

    def update_score(self, left_player, right_player, rally, best_rally):
        self.sketch.clear()
        self.sketch.goto(0, 255)
        self.sketch.write(f'MAINFRAME: {left_player}       YOU: {right_player}',
                     align='center', font=('Courier', 20, 'bold'))
        self.sketch.goto(0, 238)
        self.sketch.write(f'RALLY: {rally}     BEST: {best_rally}',
                     align='center', font=('Courier', 11, 'normal'))

    def show_overlay(self, state, left_player, right_player, best_rally):
        self.canvas.delete('overlay')
        self.canvas.create_rectangle(-245, -150, 245, 155, fill='#090909',
                                outline='#aaaaaa', width=1, tags='overlay')
        title = 'SPACE PONG' if state == 'start' else ('YOU WIN!' if right_player == WIN_SCORE else 'GAME OVER')
        self.canvas.create_text(0, -100, text=title, fill='white',
                           font=('Courier', 30, 'bold'), tags='overlay')
        self.canvas.create_text(0, -12, text=f'LONGEST RALLY: {best_rally}',
                           fill='white', font=('Courier', 14, 'bold'), tags='overlay')
        caption = f'Move mouse to play | First to {WIN_SCORE}' if state == 'start' else 'Your next adventure awaits.'
        self.canvas.create_text(0, 24, text=caption, fill='#aaaaaa',
                           font=('Courier', 11), tags='overlay')
        self.canvas.create_rectangle(*BUTTON, fill='#222222', outline='#eeeeee', tags='overlay')
        self.blink_item = self.canvas.create_text(0, 86, text='CLICK TO PLAY' if state == 'start' else 'PLAY AGAIN',
                                       fill='white', font=('Courier', 15, 'bold'), tags='overlay')
        self.canvas.create_text(0, 132, text='M  —  Music on/off', fill='#aaaaaa',
                           font=('Courier', 10), tags='overlay')
        self.canvas.tag_raise('overlay')

    def hide_overlay(self):
        self.canvas.delete('overlay')
        self.blink_item = None

    def blink(self, now):
        if self.blink_item is not None:
            self.canvas.itemconfigure(self.blink_item, state='normal' if int(now * 2) % 2 == 0 else 'hidden')

    @staticmethod
    def button_contains(x, y):
        return BUTTON[0] <= x <= BUTTON[2] and BUTTON[1] <= y <= BUTTON[3]
