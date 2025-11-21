# Turtle Crossing

A small Python Turtle project implementing a simple "cross the road" game.

Overview
- Player controls a turtle and tries to cross a road while avoiding cars.
- Cars are generated and move horizontally across the screen.

Files
- `main.py` — game loop and wiring.
- `player.py` — player (turtle) behavior and movement.
- `car_manager.py` — car creation and movement logic.
- `scoreboard.py` — scoring and game-over display.

Requirements
- Python 3.8+ (tested on 3.10+)
- Uses the built-in `turtle` module (no external packages required)

Run
1. Open a terminal/PowerShell in the project folder.
2. Run:

   python .\main.py

Notes
- This project uses the standard library `turtle` module and opens a GUI window — it won't run on headless servers without an X server.
- If you want to package or run inside a virtual environment, create one and install any tooling you need; no extra Python dependencies are required.

Contribution
- Small project for learning; contributions welcome via PRs with clear descriptions.

License
- This repository has no license file in the workspace — add one if you intend to permit reuse.

