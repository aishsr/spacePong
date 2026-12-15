"""Canvas effects. The comet trail is disabled by default."""
import math
import random
from collections import deque
from config import (ENABLE_TRAIL, TRAIL_LENGTH, TRAIL_STIPPLE, PARTICLES_PER_HIT)


class Effects:
    def __init__(self, canvas):
        self.canvas = canvas
        self.trail = deque(maxlen=TRAIL_LENGTH)
        self.trail_items = [canvas.create_oval(0, 0, 0, 0, outline='', state='hidden')
                            for _ in range(TRAIL_LENGTH)] if ENABLE_TRAIL else []
        self.particles = []

    def remember_ball(self, x, y):
        if ENABLE_TRAIL:
            self.trail.appendleft((x, y))

    def update(self, dt):
        if ENABLE_TRAIL:
            self.draw_trail()
        self.update_particles(dt)

    def clear(self):
        self.trail.clear()
        for item in self.trail_items:
            self.canvas.itemconfigure(item, state='hidden')
        for p in self.particles:
            self.canvas.delete(p['item'])
        self.particles.clear()


    def draw_trail(self):
        for i, item in enumerate(self.trail_items):
            if i >= len(self.trail):
                self.canvas.itemconfigure(item, state='hidden')
                continue
            x, y = self.trail[i]
            # Newest point is first; old points are dimmer and smaller.
            fade = 1 - (i + 1) / (TRAIL_LENGTH + 1)
            radius = 1 + 5.5 * fade
            shade = int(35 + 175 * fade)
            color = f'#{shade:02x}{shade:02x}{shade:02x}'
            self.canvas.coords(item, x - radius, -y - radius, x + radius, -y + radius)
            self.canvas.itemconfigure(item, fill=color, stipple=TRAIL_STIPPLE, state='normal')


    def spawn_starburst(self, x, y):
        for _ in range(PARTICLES_PER_HIT):
            angle = random.uniform(0, 2 * math.pi)
            speed = random.uniform(45, 200)
            life = random.uniform(0.22, 0.52)
            item = self.canvas.create_line(x, -y, x, -y, fill='white', width=2)
            self.particles.append({'x': x, 'y': y, 'vx': math.cos(angle) * speed,
                              'vy': math.sin(angle) * speed, 'life': life,
                              'total': life, 'item': item})


    def update_particles(self, dt):
        alive = []
        for p in self.particles:
            p['life'] -= dt
            if p['life'] <= 0:
                self.canvas.delete(p['item'])
                continue
            p['x'] += p['vx'] * dt
            p['y'] += p['vy'] * dt
            fade = p['life'] / p['total']
            shade = int(55 + 200 * fade)
            color = f'#{shade:02x}{shade:02x}{shade:02x}'
            x, y = p['x'], -p['y']
            self.canvas.coords(p['item'], x, y, x - p['vx'] * 0.035, y + p['vy'] * 0.035)
            self.canvas.itemconfigure(p['item'], fill=color, width=1 + fade)
            alive.append(p)
        self.particles[:] = alive
