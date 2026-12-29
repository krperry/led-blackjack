"""The extended tables: rules, tokens and privacy."""
import random
from collections import Counter

import pygame
import pytest
from helpers import make_app, run_for

from cards import cards
from classic import total
from game import BET, BETWEEN, PLAY, START, Counting, Rules, Table
from main import App
from players import OVER
from tables import CASINO, tokens

FULL = Rules(1, False, "any two cards", True, True, True)


def rigged(rules, player, dealer, more=""):
    """dealer: the open card, then the hidden one."""
    game = Table(rules)
    (a, b), (c, d) = cards(player), cards(dealer)
    game.shoe = [*reversed([a, c, b, d, *cards(more)])] 
    game.shoe = cards("2S " * 20) + game.shoe
    game.deal()
    return game


def finish(game):
    while game.moving:
        game.update(0.1)


def won(game):
    return game.tokens - START * 2       # in half tokens; the stake is 20


@pytest.mark.parametrize("mine, dealer, half", (
    ("AS KS", "9H 9C", 30), ("AS KS", "AH KC", 0), ("KS 9S", "AH KC", -20)))
def test_naturals_are_settled_at_once(mine, dealer, half):
    game = rigged(Rules(), mine, dealer)
    assert game.state == BETWEEN and won(game) == half


def test_a_natural_beats_a_drawn_21():
    game = rigged(Rules(), "7S 7H", "AH 5C", "7C 5D")
    game.act("hit")
    finish(game)
    assert total(game.dealer) == 21 and won(game) == 0
    game = rigged(FULL, "AS AH", "9H 9C", "KS KD")
    game.act("split")                    # an ace and a king is no natural
    finish(game)
    assert won(game) == 40


def test_bust_loses_even_if_the_dealer_would_bust():
    game = rigged(Rules(), "KS 6S", "KH 6H", "KD KC")
    game.act("hit")
    assert won(game) == -20 and len(game.dealer) == 2


@pytest.mark.parametrize("soft, count", ((False, 2), (True, 3)))
def test_soft_17(soft, count):
    game = rigged(Rules(hit_soft_17=soft), "KS 9S", "AH 6H", "2C")
    game.act("stand")
    finish(game)
    assert len(game.dealer) == count


def test_double_split_and_surrender():
    game = rigged(FULL, "6S 5S", "KH 9H", "9D")
    game.act("double")
    finish(game)
    assert won(game) == 40
    game = rigged(FULL, "8S 8H", "KH 7H", "KS 8D 3C KD")
    game.act("split")                    # 8 K, and 8 8
    game.act("stand")
    game.act("split")                    # 8 3, and 8 K
    assert len(game.hands) == 3
    game.act("double")                   # the 2 of spades: 13
    game.act("stand")
    finish(game)
    assert [h.result for h in game.hands] == [20, -40, 20]
    game = rigged(FULL, "KS 6H", "KH 7H")
    game.act("surrender")
    assert won(game) == -10 and game.state == BETWEEN


def test_split_aces_get_one_card_each():
    game = rigged(FULL, "AS AH", "KH 7H", "2C 3C")
    game.act("split")
    assert game.state != PLAY and [len(h.cards) for h in game.hands] == [2, 2]
    more = rigged(Rules(split=True, aces_once=False), "AS AH", "KH 7H",
                  "2C 3C")
    more.act("split")
    assert more.state == PLAY


def test_what_is_allowed():
    game = rigged(Rules(), "8S 8H", "KH 7H")
    assert game.actions() == ["hit", "stand"]
    assert not game.act("split") and len(game.hands) == 1
    game = rigged(Rules(double="9 to 11"), "8S 4H", "KH 7H")
    assert "double" not in game.actions()
    game = rigged(FULL, "8S 8H", "KH 7H")
    game.tokens = 10                     # cannot pay another stake
    assert game.actions() == ["hit", "stand", "surrender"]


@pytest.mark.parametrize("rules", (Rules(), CASINO, FULL))
def test_tokens_and_cards_are_never_lost(rules):
    game, dice = Table(rules, 7), random.Random(7)
    deck = Counter(game.shoe)
    for _ in range(400):
        if game.state == OVER:
            break
        before = game.tokens
        game.change_stake(dice.choice((-1, 1)))
        game.deal()
        while game.state == PLAY:
            assert game.tokens >= 0
            game.act(dice.choice(game.actions()))
        finish(game)
        assert game.tokens - before == sum(h.result for h in game.hands)
        table = [c for h in game.hands for c in h.cards] + game.dealer
        assert not Counter(table) + Counter(game.shoe) - deck
        game.go_on()
    assert max(deck.values()) == rules.decks


def test_no_tokens_ends_the_game():
    game = Table()
    game.tokens = 20
    game.shoe = [*reversed(cards("KS KH 6S 7H KD"))] 
    game.shoe = cards("2S " * 20) + game.shoe
    game.deal()
    game.act("hit")
    assert game.state == OVER and game.tokens == 0


def test_counting():
    game = Counting(3)
    while game.state != OVER:
        for digit in str(total(game.hand)):
            game.digit(int(digit))
        game.enter()
    assert game.right == game.ROUNDS


def test_half_tokens_in_words():
    assert tokens(3) == "1 and a half tokens" and tokens(1) == "half a token"
    assert tokens(-4) == "2 tokens" and tokens(2) == "1 token"


# ---- in the app ----------------------------------------------------------
@pytest.fixture
def app(tmp_path):
    app = make_app(tmp_path)
    app.welcoming = False
    return app


@pytest.mark.parametrize("line", [*App.PLAYS])
def test_every_game_starts_asks_and_draws(app, line):
    app.actions()[line]()
    for key in app.now.questions():
        app.key(key)
        assert len(app.spoken[-1]) > 4
    app.draw()
    app.key(pygame.K_ESCAPE)
    app.key(pygame.K_ESCAPE)
    assert app.page == "game" and app.count_in <= 0


@pytest.mark.parametrize("line", ("Standard table", "Casino table",
                                  "Custom table"))
def test_the_hidden_card_is_never_told_too_soon(app, line):
    app.start_play(line, 11)
    for _ in range(25):
        app.spoken.clear()
        app.key(pygame.K_RETURN)
        run_for(app, 1, 0.05)
        for key in "cvtakr":
            if app.game.state == PLAY:
                app.key(ord(key))
        if app.game.state == PLAY:
            hidden = app.game.dealer[1]
            told = " ".join(app.spoken[:-1])
            seen = [*app.game.hand.cards, app.game.dealer[0]]
            assert hidden in seen or hidden.name not in told
            app.draw()
            app.key(pygame.K_s)
            run_for(app, 6, 0.05)
        assert app.game.state == BETWEEN
        app.key(pygame.K_l)
        assert "The dealer has" in app.spoken[-1]
        app.key(pygame.K_RETURN)
        assert app.game.state == BET
        app.log = app.now.log.clear()
