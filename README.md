# Rock Paper Scissors

A simple Rock Paper Scissors desktop game built with Python and Tkinter.

## Features
- Tkinter graphical interface
- Random computer move
- Win/draw/loss result
- Player and computer score tracking
- Reset button

## Requirements
- Python 3.10+ recommended
- Tkinter (usually included with standard Python installations)

## Run
Keep `GUI.py` and `game.py` in the same folder, then run:

```bash
python GUI.py
```

## Project structure
```text
Rock-Paper-Scissors/
├── GUI.py
├── game.py
├── README.md
└── .gitignore
```

## How it works
`GUI.py` displays the interface and passes the player's move to the `Game` class.
`game.py` handles game rules, computer selection, and score tracking.

## Optional: Build a Windows executable
Install PyInstaller:

```bash
python -m pip install pyinstaller
```

Then, from this folder:

```bash
python -m PyInstaller --onefile --windowed --name RockPaperScissors GUI.py
```

The executable is created in `dist/`. Test it on your computer before sharing.

## Author
Hrishet Pratap Singh
Divanshika Chandel
