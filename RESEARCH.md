# Research

The game that Play starts is the blackjack side of Entex's Jackpot of 1980,
whose full name was Electronic Jackpot: Gin Rummy and Black Jack. This says
what is known about it, how it was found, and what is a guess.

## Sources

Read in December 2026:

- **Manual:** [Internet
  Archive](https://archive.org/details/manuals-handheld-games-Entex-GinRummy)
- [Handheld Empire on Jackpot](https://handheldempire.com/game.jsp?game=637)
- [Pagat on blackjack](https://www.pagat.com/banking/blackjack.html), for the
  extended tables

## How the original plays

| Fact | Finding | Source |
|---|---|---|
| Display | a wide blue-green display; the dealer is on the left, you are on the right; the suit is a sign at one of four corners | manual |
| Betting | after the deal, before any card is seen; 1 to 999 | manual |
| Dealer | draws up to 16, stands on 17 | manual |
| Player | at most three more cards | manual |
| Double | only when the first two cards make 11 | manual |
| Split | two cards of the same rank, once | manual |
| Special hands | ace and ten 2 times, 7-7-7 3 times, 6-7-8 2 times, five cards 2 times the bet | manual |
| Deck | shuffled again after 38 cards | manual |
| Ties | nobody wins, and there is no sound | manual |

## Guesses and choices

- What happens when both have 21 with two cards. Here nobody wins.
- Whether the dealer is stopped at five cards. Here he is, because the display
  has no more places.
- The words soft and hard are not in the manual. It says that the dealer
  stands on 17, so here he stands on a soft 17 too.
- All sounds. The manual only says when there are any.

## Not in the original

- The sounds that tell a blind player what the lights show, and all speech.
  One setting turns them off.
- The keys C, U and A, and the high score
- Enter also deals and starts a bet

## The rules of the tables

The standard table is the usual baseline: one deck, the dealer looks for a
blackjack first, stands on all 17s, and a blackjack pays 3 to 2. Rules differ
between casinos, so the others are options. These are choices of this game:
200 tokens at the start, stakes from 2 to 100, up to four hands after splits,
doubling after a split, no insurance, and shuffling when a quarter of the
cards or 15 are left.

## Where everything here comes from

- **Rules, drawing and words:** written for this game.
- **Sounds:** made from arithmetic by `sounds.py` and `waves.py`. There are no
  recordings of any device, and no music.
- **Voice in the opening announcement:** the speech that comes with Windows.
- **Code for menus, speech and sound:** adapted from LED Baseball and LED
  Football, by the same author, under the MIT License.
- **Icon:** drawn by `picture.py`.

No program, picture or recording of the handheld is in this game. The manual
and pictures were only used to learn how it plays and what it looks like.
