# Cursor Beacon

A lightweight accessibility utility that helps people with low vision locate their mouse cursor.

Developed as part of Project Forge.

## Features

- High-contrast black and white cursor ring
- Transparent, click-through overlay
- Adjustable size, thickness and display duration
- Persistent preferences
- Global keyboard shortcuts
- System tray integration

## Compatibility

Currently tested on Linux Mint using X11. Wayland, Windows and macOS support have not yet been verified.

## Installation

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python main.py
```

## Keyboard shortcuts

| Shortcut | Action |
|---|---|
| Ctrl+Alt+B | Locate cursor |
| Ctrl+Alt+Q | Quit application |

## Project mission

Making everyday technology more accessible through free and open-source software.
