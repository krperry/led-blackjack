# LED Blackjack

The blackjack of Entex's Jackpot of 1980, made again for blind and sighted
players. You can play it entirely by ear. Sighted players get the pocket game
with its blue-green cards. Both play the same game by the same rules.

The bets are tokens. No real money is ever involved.

Play starts the original. To play the newer games, set Game type in the main
menu to extended.

## Start

On Windows, download the installer from the [latest
release](https://github.com/krperry/led-blackjack/releases/latest) and run it.
You do not need Python or an administrator password. The installer is not
signed, so Windows may warn about it. If there is no release yet, run it from
the source code.

To run from the source code, install [uv](https://docs.astral.sh/uv/) and use:

    uv run main.py

It speaks through JAWS, NVDA or another running screen reader, and uses
Windows speech if there is none.

New to the game? Open Help, then Learn the sounds.
[ACCESSIBILITY.md](ACCESSIBILITY.md) teaches the game by ear.

## How to play

This plays the blackjack of Entex's Jackpot of 1980. The machine is the
dealer. Get closer to 21 than the dealer, but not over it. An ace is 1 or 11,
and the picture cards are 10.

Press D to deal. All cards lie face down. Press B, type a bet from 1 to 999,
and press Enter, which is the key GO. Then you see your cards and the dealer's
second card.

H hits, which means one more card, up to three. S stands. The dealer draws up
to 16 and stands on 17. An equal hand wins nothing.

X doubles the bet for one more card. You can only do that when your first two
cards make 11. P splits two cards of the same rank, such as two sixes, into
two hands. Each has the same bet.

Some hands win more. An ace with a ten or a picture wins twice the bet. So do
6, 7 and 8, and any five cards that are not over 21. Three sevens win three
times the bet.

T, before you deal, tells your winnings. They can go below zero. After 38
cards the deck is shuffled again.

| Key | What it does |
|---|---|
| D | Deal |
| B | Bet, then type a number |
| 0 to 9 | The bet |
| Delete | Clear entry |
| Enter | Go. It ends a bet, and deals after a hand. |
| H | Hit |
| S | Stand |
| X | Double |
| P | Split |
| T | Total: what you have won or lost |
| C | Your cards |
| U | The dealer's cards |
| A | What you can do now |

These keys work in every game:

| Key | What it does |
|---|---|
| R | What happened last |
| Backspace, or Grave (`) | The last message again |
| F1 | What to do now. Press it again for the full help page. |
| Escape | Stop the game and open the game menu |

The question keys never change the game. The mouse can press the keys and
cards in the picture, but is never needed.

## Choose a game

The main menu has Play, Game type, the game, Options, High scores, Settings
and Help. The game remembers what you chose, also the next time you start it.

Game type is original or extended.

### The original game

Options:

- **Computer speed:** slow; regular; fast. At first regular. How long the
  dealer waits before a card.

### The extended games

- **Standard table:** one deck. Hit or stand, a blackjack pays 3 to 2, and the
  dealer stands on every 17.
- **Casino table:** six decks. The dealer hits soft 17, and you can double,
  split and surrender.
- **Custom table:** your own rules, from Options

Options:

- **Computer speed:** slow; regular; fast. At first regular. How long the
  dealer waits before a card.
- **Decks:** 1; 2; 4; 6; 8. At first 2. For the custom table, as are the lines
  after it.
- **Dealer hits soft 17:** on or off. At first off. A soft 17 has an ace that
  counts 11.
- **Double down:** off; 9 to 11; any two cards. At first any two cards. On
  which first two cards.
- **Split pairs:** on or off. At first on.
- **One card for split aces:** on or off. At first on. Off: split aces can go
  on hitting.
- **Surrender:** on or off. At first off. Give up at once and lose half.
- **Practice:** Open table; Count the hand.

## How to play the extended games

### Blackjack tables

Get closer to 21 than the dealer, but not over it. You start with 200 tokens,
which are worth nothing outside the game. Up and Down Arrow choose the stake,
and Enter deals.

You see your two cards and the dealer's first one. H hits and S stands. The
dealer draws up to 16 and stands on 17. An equal hand gives your stake back.

An ace with a ten or a picture as your first two cards is a blackjack. It pays
three tokens for two, and beats any other 21. The dealer looks for a blackjack
before you play.

At the casino table and the custom table there is more. D doubles the stake
for exactly one more card. P splits two cards of the same rank into two hands,
up to four. U surrenders: you give up at once and lose only half.

A soft hand has an ace that counts 11. A soft 17 can go on without going over
21. At the casino table the dealer draws on it.

The shoe is shuffled before a round when a quarter of it is left, or 15 cards.
There is no insurance. The game ends when you cannot pay the lowest stake.

| Key | What it does |
|---|---|
| Up and Down Arrow | Choose the stake |
| Enter | Deal, or go on after a round |
| H | Hit |
| S | Stand |
| D | Double |
| P | Split |
| U | Surrender |
| C | Your cards |
| V | The dealer's cards |
| T | Tokens and stake |
| A | What you can do now |
| K | How this session goes |
| L | The last three rounds, card by card |

### Count the hand

Practice adding up. You hear a hand, type what it is worth and press Enter. An
ace counts 11 if that does not go over 21, or else 1. There are ten hands, and
some are over 21.

| Key | What it does |
|---|---|
| 0 to 9 | Type the total |
| Enter | Answer |
| C | The cards again |

## Practice

Practice is in Options, when Game type is extended.

- **Open table:** one deck, all choices, and both cards of the dealer are open
- **Count the hand:** ten hands to add up

## Game controller

You can play with a game controller, but you never need one. Turn on Game
controllers in Settings, and it works as soon as you connect it. The names are
those of an Xbox controller. On a PlayStation controller, A is Cross, B is
Circle, X is Square and Y is Triangle.

### The original game

| Control | What it does |
| --- | --- |
| Directional pad or left stick, left and right | Choose a character to type. A types it. The bet. |
| A | Type the character that you chose. If you chose none: Go. It ends a bet, and deals after a hand. |
| Right trigger | Go. It ends a bet, and deals after a hand. |
| B | Stand. |
| X | Hit. |
| Y | Double. |
| Left bumper | Split. |
| Right bumper | Deal. |
| Left trigger | Your cards. |
| Right stick, up and down | Choose one of these, and press the stick to do it: Bet, then type a number; Clear entry; Total: what you have won or lost; The dealer's cards; What you can do now. |

### Blackjack tables

| Control | What it does |
| --- | --- |
| Directional pad or left stick, up and down | Choose the stake. |
| A | Deal, or go on after a round. |
| B | Stand. |
| X | Hit. |
| Y | Double. |
| Left bumper | Split. |
| Right bumper | Surrender. |
| Left trigger | Your cards. |
| Right trigger | The dealer's cards. |
| Right stick, up and down | Choose one of these, and press the stick to do it: Tokens and stake; What you can do now; How this session goes; The last three rounds, card by card. |

### Count the hand

| Control | What it does |
| --- | --- |
| Directional pad or left stick, left and right | Choose a character to type. A types it. Type the total. |
| A | Type the character that you chose. If you chose none: Answer. |
| Right trigger | Answer. |
| X | The cards again. |

### In every game

| Control | What it does |
| --- | --- |
| Start | Stop the game and open the game menu, or go on. |
| Back | What to do now. Press it again for the full help page. |
| Press the left stick | The last message again. |

### In the menus

| Control | What it does |
| --- | --- |
| Directional pad or left stick | Up and down choose a line. Hold it to go on. Left goes back. |
| A | Choose the line. |
| B | Go back. |
| X | The last message again. |
| Left and right bumper | The first and the last line. |
| Back | Help. |

The controller vibrates with what happens in the game, if it can. Controller
vibration, in Settings, turns that on or off.

## Updates and problem reports

If you installed this game by itself, it can look for a new version. Choose
Check for updates in the main menu. If there is one, you hear its number, and
you decide whether to install it. Your scores and settings stay. The game
looks by itself only if you turn on Look for updates at the start, in
Settings. Then it asks GitHub, where the game is published, and tells it
nothing about you.

If the game stops with an error or does not answer any more, it writes a
report. The next time you open the game, it asks what to do with it. You can
also choose Send a problem report in the Help menu. You can read the report,
save a copy, write an email with it, or delete it. Nothing is ever sent until
you send the email yourself.

The report tells what went wrong in the game, and the versions of the game, of
Windows and of your screen reader. Your name, your files and other personal
information are not in it. Open the log folder shows where the reports are.
Only the last five are kept.

If you play this game in LED Games, the lines for updates and reports are in
the Settings of LED Games instead. Game controllers, Controller vibration,
Sounds for blind players and the Opening announcement follow the Settings of
LED Games there, until you change one of them in this game.

## Settings

The game remembers your choices and high scores in `%APPDATA%\LED Blackjack`.

- Sounds for blind players: on or off. When off, a game has only the game
  sounds and no speech. Then it plays like the handheld.
- Game sounds: on or off. These are all the other sounds in a game.
- Announcements: full, short or off
- Speakers: stereo or mono
- Volumes: a master volume and one for each kind of sound. Each can be turned
  off.
- Display: brightness, high contrast, full screen. The window can be any size.
- Opening announcement: on, off, or play it now
- Try the sound device again: if it did not open at the start
- Restore the default settings: asks first

Settings change what you hear and see. They never make the game easier. Your
screen reader sets the volume of the speech.

## Menus

Use Up and Down Arrow or Tab, then Enter or Right Arrow. Left Arrow or Escape
goes back. The mouse also works. Leaving the window stops the game.

## Opening announcement

An announcer welcomes you each time the game starts. Any key skips it, and it
can be turned off or played again in Settings. The words are in
`assets/announcement.txt`. This makes `assets/welcome.wav` from them with
Windows speech:

    uv run make_announcement.py

To use a better voice, record the words and the last line as two 16-bit WAV
files:

    uv run make_announcement.py --voice words.wav --call shout.wav

## Build the Windows installer

    pwsh -File build.ps1

This compiles the game with PyInstaller, runs a self-test on the result and
makes `dist/LEDBlackjackSetup-<version>.exe` with Inno Setup 6. If Inno Setup
is not in `C:\tools\Inno Setup 6`, change the path in `build.ps1`.

The game is made for Windows. The rules, sounds and picture should also work
on Linux and macOS, but that has not been tried.

## Make a release

1. Set the new version in `main.py` and `pyproject.toml`.
2. Add a part for it to the top of `CHANGELOG.md`.
3. Commit and push to `main`.
4. Run `pwsh -File release.ps1`.

## Files

- `classic.py`: the rules of the original, with no sound, picture or keys
- `handheld.py`: its keys, words and sounds
- `game.py`: the rules of the extended tables, and the tokens
- `tables.py`: their keys, words and sounds
- `gamepad.py` and `gamepad_keys.py`: game controllers, the same in all LED
  games
- `main.py`: the menus, options and high scores
- `cards.py`: cards: the deck, their names and how they look
- `vfd.py`: the look of the pocket card games
- `tablesounds.py`: sounds that several games share
- `players.py`: one running game, and the app around it
- `engine.py`: the steady clock under the rules
- `gamemenu.py` and `shell.py`: menus, speech, settings and the window
- `picture.py`, `device.py` and `panel.py`: the drawing
- `sounds.py` and `waves.py`: every sound, made from arithmetic
- `make_announcement.py`, `make_icon.py` and `make_help.py`: make the files in
  `assets`
- `tests/`: run with `uv run pytest`

More to read: [ARCHITECTURE.md](ARCHITECTURE.md), [RESEARCH.md](RESEARCH.md),
[TESTING.md](TESTING.md), [CHECKLIST.md](CHECKLIST.md),
[CHANGELOG.md](CHANGELOG.md) and [ANNOUNCEMENT.md](ANNOUNCEMENT.md).

## License and credits

LED Blackjack is open source under the [MIT License](LICENSE). It is by Ken
Perry and builds on [LED Baseball](https://github.com/krperry/led-baseball)
and [LED Football](https://github.com/krperry/mattal-football).

The installer also contains Python, pygame-ce (LGPL), numpy,
accessible_output2 and other libraries under their own licenses. Their texts
are in the `licenses` folder where the game is installed.

This is a fan-made game. It is not connected with Entex, and contains no part
of its programs, manuals, recordings or artwork.
