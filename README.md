# Space Pong — Ashtorium

A monochrome space arcade made with Python Turtle, Pillow and Pygame.

## Run locally

1. Extract this folder. Copy your existing `retroBeat.mp3` and `nebula.png` (or `nebula.webp`, `nebula.jpg`, `nebula.jpeg`) into the same folder as `main.py`. Your existing `background.gif` and `space_pong_record.txt` can also be copied here. The game generates these files as needed. The original uploaded WebP filename is also recognized. No media is bundled in this code-only archive.
2. In a terminal in this folder, run `python -m pip install -r requirements.txt`.
3. Run `python main.py` (or select `main.py` in your IDE). Do not run helper modules individually.

Move your mouse vertically to control the right paddle. Press M to toggle music. First to 10 wins; click Play Again to restart. The game can run without music or a background if the media files are missing.

## Modules

- `main.py`: entry point
- `game.py`: state, input, scoring, and main loop
- `config.py`: all key dimensions, speed, volume, and effect options
- `entities.py`: outlined Turtle shapes
- `physics.py`: collisions, ball movement, PC movement
- `effects.py`: starburst and optional comet trail
- `audio.py`: music and generated sound effects
- `ui.py`: window, background, scoreboard, overlays
- `storage.py`: persistent rally record

Set `ENABLE_TRAIL = True` in `config.py` to restore the optional 50%-stippled trail. It is off by default. There is no center line. The ball radius is 10 px. Asset paths are relative to the project folder, independent of the IDE working directory.

The modules do not open a window or start music on import. `main.py` creates the `Game` and runs it. Keep the modules together in one directory.
