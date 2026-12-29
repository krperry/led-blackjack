# Testing

## Automatic tests

    uv run pytest

- `tests/test_classic.py`: the original, its rules and its keys
- `tests/test_game.py`: the tables, tokens and hidden cards
- `tests/test_shell.py`, `tests/test_menu.py` and
  `tests/test_sound_switches.py`: menus, settings, speech, stopping, high
  scores and missing sound devices

They use dummy sound and video devices, and also run on GitHub for every push.
The build script starts the compiled game with `--self-test`, which checks its
files, its sound device and its speech libraries.

## What the tests of this game cover

- Aces that count 1 or 11, soft and hard
- The special hands and the double and split of the original
- A blackjack against 21, against another blackjack, and against a bust
- Doubles, splits, split aces and surrender
- That no card is ever there too often, and no token is lost
- That the dealer's hidden card is never told too soon

## Tests that need a person

None of these had been done when version 1.0.0 was made.

- [ ] JAWS: every menu, a whole game, every question key
- [ ] NVDA: the same
- [ ] Windows speech with no screen reader running: the same
- [ ] A Monarch or another braille display
- [ ] Learn the sounds from scratch with ACCESSIBILITY.md
- [ ] A whole game in mono with one ear
- [ ] A whole game by keyboard with the screen off
- [ ] A blind and a sighted player taking turns
- [ ] Whether any sound is unpleasant, too loud or hides another
- [ ] Install, play and uninstall on a clean computer
- [ ] High contrast and full screen, by a player with low vision

## Known limits

- The delay from a key press to the sound was not measured.
- The installer is not signed.
- Linux and macOS have not been tried.
