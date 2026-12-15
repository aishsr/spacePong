import time
import turtle
import tkinter

# Configuration
from config import PADDLE_X, WIN_SCORE, MAX_DT, FRAME_MS

# Core
from src.core.entities import create_entities
from src.core.physics import (
    clamp_paddle,
    move_pc_paddle,
    reset_ball,
    accelerate,
    move_ball
)

# Graphics
from src.graphics.effects import Effects
from src.graphics.ui import UI, create_screen

# Services
from src.services.audio import Audio
from src.services.storage import load_record, save_record


class Game:
    def __init__(self):
        self.screen = create_screen()
        self.canvas = self.screen.getcanvas()
        self.left_pad, self.right_pad, self.ball = create_entities()
        self.ui = UI(self.canvas)
        self.effects = Effects(self.canvas)
        self.audio = Audio()

        self.left_player = self.right_player = self.rally = 0
        self.best_rally = load_record()
        self.state = 'start'
        self.mouse_y = 0
        self.last_time = time.perf_counter()
        self.running = False

        self.canvas.bind('<Motion>', self.move_mouse)
        self.canvas.bind('<Button-1>', self.start_game)
        self.screen.listen()
        self.screen.onkeypress(self.audio.toggle_music, 'm')
        self.screen.getcanvas().winfo_toplevel().protocol('WM_DELETE_WINDOW', self.close)

    def move_mouse(self, event):
        self.mouse_y = -self.canvas.canvasy(event.y)

    def update_score(self):
        self.ui.update_score(self.left_player, self.right_player, self.rally, self.best_rally)

    def show_overlay(self):
        self.ui.show_overlay(self.state, self.left_player, self.right_player, self.best_rally)

    def reset_ball(self):
        reset_ball(self.ball)
        self.effects.clear()

    def start_game(self, event=None):
        if self.state == 'playing':
            return
        if event is not None:
            x, y = self.canvas.canvasx(event.x), self.canvas.canvasy(event.y)
            if self.state == 'game_over' and not self.ui.button_contains(x, y):
                return
            self.mouse_y = -y
        self.left_player = self.right_player = self.rally = 0
        self.ui.hide_overlay()
        self.state = 'playing'
        self.left_pad.goto(-PADDLE_X, 0)
        self.right_pad.goto(PADDLE_X, clamp_paddle(self.mouse_y))
        self.reset_ball()
        self.update_score()
        self.last_time = time.perf_counter()

    def paddle_hit(self):
        accelerate(self.ball)
        self.rally += 1
        if self.rally > self.best_rally:
            self.best_rally = self.rally
            save_record(self.best_rally)
        self.effects.spawn_starburst(self.ball.xcor(), self.ball.ycor())
        self.audio.play('hit')
        self.update_score()

    def score_point(self, player):
        if player == 'pc':
            self.left_player += 1
        else:
            self.right_player += 1
        self.rally = 0
        if max(self.left_player, self.right_player) >= WIN_SCORE:
            self.state = 'game_over'
            self.audio.play('win' if self.right_player == WIN_SCORE else 'lose')
            self.effects.clear()
            self.update_score()
            self.screen.update()
            if self.running:
                self.show_overlay()
        else:
            self.audio.play('score')
            self.reset_ball()
            self.update_score()

    def game_loop(self):
        if not self.running:
            return
        now = time.perf_counter()
        dt = min(now - self.last_time, MAX_DT)
        self.last_time = now
        if self.state == 'playing':
            move_pc_paddle(self.left_pad, self.ball, dt)
            self.right_pad.sety(clamp_paddle(self.mouse_y))
            self.effects.remember_ball(self.ball.xcor(), self.ball.ycor())
            scorer = move_ball(self.ball, self.left_pad, self.right_pad, dt, self.paddle_hit)
            if scorer is not None:
                self.score_point(scorer)
            if self.running and self.state == 'playing':
                self.effects.update(dt)
                self.screen.update()
        elif self.state == 'start':
            self.ui.blink(now)
        if self.running:
            self.screen.ontimer(self.game_loop, FRAME_MS)

    def close(self):
        self.running = False
        self.audio.close()
        try:
            self.screen.bye()
        except (turtle.Terminator, tkinter.TclError):
            pass

    def run(self):
        self.running = True
        try:
            self.audio.start()
            self.update_score()
            self.screen.update()
            if not self.running:
                return
            self.show_overlay()
            self.game_loop()
            self.screen.mainloop()
        except turtle.Terminator:
            pass
        finally:
            self.running = False
            self.audio.close()
