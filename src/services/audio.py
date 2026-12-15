"""Optional music and synthesized arcade sound effects."""
import math
from array import array
from config import (MUSIC_FILE, MUSIC_VOLUME, SFX_VOLUME)

try:
    import pygame
except ImportError:
    pygame = None


class Audio:
    def __init__(self):
        self.ready = False
        self.music_muted = False
        self.sounds = {}

    def start(self):
        if pygame is None:
            print('Install pygame to enable audio: python -m pip install pygame')
            return
        try:
            pygame.mixer.init(frequency=44100, size=-16, channels=2, buffer=512)
            self.ready = True
            self.sounds['hit'] = self.make_beep([(650, 0.055)])
            self.sounds['score'] = self.make_beep([(440, 0.08), (660, 0.10)])
            self.sounds['win'] = self.make_beep([(523, 0.10), (659, 0.10), (784, 0.20)])
            self.sounds['lose'] = self.make_beep([(392, 0.12), (262, 0.20)])
            pygame.mixer.music.load(str(MUSIC_FILE))
            pygame.mixer.music.set_volume(MUSIC_VOLUME)
            pygame.mixer.music.play(-1)
        except (pygame.error, OSError) as error:
            print('Audio setup:', error)

    def make_beep(self, notes):
        rate, _, channels = pygame.mixer.get_init()
        samples = array('h')
        for frequency, duration in notes:
            count = int(rate * duration)
            for i in range(count):
                t = i / rate
                envelope = min(1.0, t / 0.005, (count - i) / (rate * 0.018))
                wave = 1 if math.sin(2 * math.pi * frequency * t) >= 0 else -1
                value = int(8000 * envelope * wave)
                samples.extend([value] * channels)
        sound = pygame.mixer.Sound(buffer=samples.tobytes())
        sound.set_volume(SFX_VOLUME)
        return sound

    def play(self, name):
        if self.ready and name in self.sounds:
            self.sounds[name].play()

    def toggle_music(self):
        if self.ready:
            self.music_muted = not self.music_muted
            pygame.mixer.music.set_volume(0 if self.music_muted else MUSIC_VOLUME)

    def close(self):
        if pygame is not None and pygame.mixer.get_init():
            pygame.mixer.music.stop()
            pygame.mixer.quit()
        self.ready = False
