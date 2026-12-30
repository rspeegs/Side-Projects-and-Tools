import random

from card import Card, SUITS

class Deck:
    """A shuffled set of 52 cards."""

    def __init__(self):
        self.cards = [Card(s, r) for s in SUITS for r in range(1, 14)]
        random.shuffle(self.cards)

    def deal(self, count):
        dealt, self.cards = self.cards[:count], self.cards[count:]
        return dealt