"""The original Jackpot, checked against its manual."""
import random

import pygame
import pytest
from helpers import heard, make_app, run_for

from cards import cards, new_deck
from classic import DONE, IDLE, PLAY, Jackpot, bonus, total, worth
from gamemenu import THE_ORIGINAL


def rigged(mine, dealer, more="", bet=10):
    """Cards in the order they are drawn."""
    game = Jackpot()
    a, b = cards(mine)
    game.deck = [*reversed([a, b, *cards(dealer), *cards(more)])]
    game.deal()
    game.bet_key()
    for digit in str(bet):
        game.digit(int(digit))
    game.go()
    return game


def finish(game):
    while game.moving:
        game.update(0.1)


@pytest.mark.parametrize("hand, points, soft", (
    ("AS KS", 21, True), ("AS AH", 12, True), ("AS AH 9C", 21, True),
    ("AS AH 9C 5D", 16, False), ("AS 6H", 17, True), ("KS QH 2C", 22, False),
    ("AS AH AC AD", 14, True)))
def test_what_hands_are_worth(hand, points, soft):
    assert worth(cards(hand)) == (points, soft)


@pytest.mark.parametrize("hand, times", (
    ("AS KS", 2), ("7S 7H 7C", 3), ("6S 7H 8C", 2), ("2S 3S 4H 2C 5D", 2),
    ("9S 9H", 1), ("KS KH 2C", 0), ("5S 6S KH", 1)))
def test_bonus_hands(hand, times):
    assert bonus(cards(hand)) == times


def test_the_order_of_keys():
    game = Jackpot()
    game.hit()
    game.go()
    assert game.state == IDLE
    game.deal()
    game.go()                            # there is no bet yet
    assert game.state == "dealt" and not game.shown
    game.bet_key()
    for digit in (0, 0):
        game.digit(digit)
    game.go()
    assert game.state == "bet"           # zero is no bet
    game.clear()
    for digit in (9, 9, 9, 9):
        game.digit(digit)
    game.go()
    assert game.bet == 999


def test_dealer_draws_to_16_and_stands_on_17():
    game = rigged("KS 9S", "KH 6H", "AC 5D")
    game.stand()
    finish(game)
    assert total(game.dealer) == 17 and game.won == 10
    game = rigged("KS 9S", "AH 6H", "5C")
    game.stand()
    finish(game)
    assert len(game.dealer) == 2         # stands on soft 17 too


def test_bust_tie_and_21():
    game = rigged("KS 9S", "KH 9H", "5C")
    game.hit()
    assert game.state == DONE and game.won == -10
    game = rigged("KS 9S", "KH 9H")
    game.stand()
    finish(game)
    assert game.won == 0 and not game.flash
    game = rigged("KS 5S", "KH 9H", "6C")
    game.hit()                           # 21 stands by itself
    finish(game)
    assert game.state == DONE and game.won == 10


def test_first_two_cards_with_21_end_the_hand():
    assert rigged("AS KS", "9H 9C").won == 20
    assert rigged("9S KS", "AH KC").won == -10
    assert rigged("AS KS", "AH KC").won == 0


def test_special_hands_pay_more():
    game = rigged("7S 7H", "KH 9C", "7D")
    game.hit()
    assert game.state == DONE and game.won == 30
    game = rigged("2S 3H", "KH 9C", "4D 2C 3C")
    for _ in range(3):
        game.hit()
    assert game.state == DONE and game.won == 20


def test_double_only_on_11():
    game = rigged("KS 5S", "KH 9H")
    game.double()
    assert game.bet == 10 and game.state == PLAY
    game = rigged("6S 5S", "KH 9H", "9D")
    game.double()
    finish(game)
    assert game.won == 20 and len(game.hand) == 3


def test_split():
    game = rigged("6S 5S", "KH 9H")
    game.split()
    assert len(game.hands) == 1
    game = rigged("8S 8H", "KH 7H", "KS 2C 9D")
    game.split()
    assert game.hands[0] == cards("8S KS")
    game.stand()
    assert game.hands[1] == cards("8H 2C") and game.at == 1
    game.hit()                           # 19
    game.stand()
    finish(game)
    assert game.won == 20 and game.wins == [1, 1]


def test_reshuffled_after_38_cards_and_no_card_twice():
    game, dice, seen = Jackpot(5), random.Random(5), []
    for _ in range(200):
        game.deal()
        if ("reshuffled",) in game.take_events():
            assert len(seen) >= 38
            seen = []
        game.bet_key()
        game.digit(1)
        game.go()
        while game.state == PLAY:
            dice.choice((game.hit, game.stand, game.split, game.double))()
        finish(game)
        seen += [card for hand in (*game.hands, game.dealer)
                 for card in hand]
        assert len(seen) == len(set(seen)) == game.dealt
    assert sorted(new_deck(dice)) == sorted(set(new_deck(dice)))


# ---- by ear --------------------------------------------------------------
@pytest.fixture
def app(tmp_path):
    app = make_app(tmp_path)
    app.welcoming = False
    app.start_play(THE_ORIGINAL, 4)
    return app


def test_a_hand_through_the_keys(app):
    for key in "db25":
        app.key(ord(key))
        run_for(app, 0.8)
    app.key(pygame.K_c)
    assert "not open" in app.spoken[-1]
    hidden = app.game.dealer[0].name
    app.key(pygame.K_RETURN)
    run_for(app, 1)
    assert app.game.bet == 25 and "Bet 25" in app.spoken[-1]
    app.key(pygame.K_u)
    if app.game.state == PLAY:
        assert hidden not in " ".join(app.spoken)
        app.key(pygame.K_s)
        run_for(app, 6)
    assert "Press D to deal" in app.spoken[-1]
    assert heard(app, "bet")
    app.key(pygame.K_t)
    assert "won" in app.spoken[-1] or "lost" in app.spoken[-1] or (
        "zero" in app.spoken[-1])
    app.draw()


def test_the_window_hides_what_is_hidden(app):
    game = app.game
    game.deal()
    assert app.now.slots().count("back") == 4
    game.bet_key()
    game.digit(3)
    assert app.now.slots()[-1] == "3"
    game.go()
    if game.state == PLAY:
        assert app.now.slots()[0] == "back"
        assert app.now.slots()[1] == game.dealer[1]
