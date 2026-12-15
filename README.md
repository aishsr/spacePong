# Space Pong

**ASHTORIUM / EXPERIMENT 001**

A monochrome reimagining of the classic Pong arcade game, set against a distant nebula. Defend your space station, rally an asteroid, and challenge the Mainframe.

Built with Python, pixel art, and a love of all things space.

<p align="center">
  <img src="assets/images/preview.gif" alt="Space Pong gameplay" width="500">
</p>

## Features

- Grayscale space-station paddles and a pixel-art asteroid
- Nebula background and retro arcade soundtrack
- Single-player gameplay against a computer opponent
- Increasing asteroid speed with every paddle hit
- Starburst impact particles and an optional comet trail
- Live scoring, rally tracking, and local longest-rally storage
- Start screen, game-over screen, and replay

## Getting started

You'll need Python 3 with Tkinter (Turtle), Pillow, and Pygame. On Linux, Tkinter may need to be installed separately.

```bash
git clone https://github.com/aishsr/spacePong.git
cd spacePong
python -m pip install -r requirements.txt
```

Create the `data/` directory if it does not exist:

```bash
mkdir data
```

Launch the game from the project root:

```bash
python main.py
```

Use `python3` instead of `python` if required by your system.

## How to play

| Control | Action |
| --- | --- |
| Left click | Start the game / select Play Again |
| Mouse movement | Move your paddle vertically |
| M | Toggle background music |

You control the right paddle. The Mainframe controls the left. Return the asteroid to keep your rally alive. The first player to score 10 points wins.

## Project structure

```text
spacePong/
├── assets/
│   ├── audio/         # Background music
│   ├── images/        # Nebula background
│   └── sprites/       # Paddle and asteroid pixel art
├── data/              # Local rally record (created locally)
├── docs/              # Gameplay GIF
├── src/
│   ├── core/          # Game loop, entities, physics
│   ├── graphics/      # UI, effects, sprite generation
│   └── services/      # Audio and record storage
├── config.py          # Shared game settings
├── main.py            # Entry point
└── requirements.txt
```

## Customization

Edit `config.py` to experiment with ball speed, opponent difficulty, paddle dimensions, music volume, background brightness, and winning score. Set `ENABLE_TRAIL = True` to enable the optional comet trail.

The game's pixel-art sprites are defined in `src/graphics/sprites.py`.

## Built with

- Python — game logic and application structure
- Turtle / Tkinter — window, rendering, and controls
- Pillow — background processing and pixel-art sprite generation
- Pygame — background music and retro sound effects

## Asset credits

- Background: `assets/images/nebula.png` — original source and licence to be confirmed.
- Music: `assets/audio/retroBeat.mp3` — original source and licence to be confirmed.
- Paddle and asteroid sprites: generated programmatically for Space Pong.

Third-party media remain subject to their respective licences.

---

*Ashtorium — a little collection of creative coding experiments inspired by art, science, and the cosmos.*
