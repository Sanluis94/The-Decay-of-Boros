# The Decay of Boros

A keyboard-driven 2D platform game built with Python and Pygame.

## Run from source

Use Python 3.10–3.12 and run the following from the repository root:

```sh
python -m pip install -r requirements.txt
python Code/main.py
```

Use Up/Down and Enter in the main menu, or choose **Controles** to see the full keyboard guide. On the overworld map, use A/D or Left/Right to select a level and Space to enter. Use Enter to continue from a story screen. In a level, move with A/D or Left/Right, jump with Space/W/Up, hold Left Shift while moving to run, and shoot with K. Escape returns to the main menu.

The source uses the artwork, fonts and level layouts checked in alongside it. These instructions do not rebuild the existing executable.

If you are on Windows, a historical build is checked in as `Code/The decay of Boros.exe`. It does not contain the fixes in the current Python source. The source version saves unlocked chapters locally and resumes at the newest one. It does not save mid-level. To reset the campaign, remove `decay-of-boros/progress.json` from Local AppData on Windows or from your XDG data folder (normally `~/.local/share`) elsewhere. A defeat returns you to the map without locking chapters you earned.

## Smoke tests

Run `python -m unittest discover -s tests` from the repository root. The tests use SDL's dummy drivers and do not need a graphical display or speakers.
