import copy

from deck import Deck
from piles import Column, Foundation, Pile

class Game:
    """The rules and state of one game. Knows nothing about the screen."""

    def __init__(self):
        deck = Deck()
        self.columns = []
        for size in range(1, 8):
            column = Column(deck.deal(size))
            column.top.face_up = True
            self.columns.append(column)
        self.stock = Pile(deck.deal(24))
        self.waste = Pile()
        self.foundations = [Foundation() for _ in range(4)]
        self.history = []
        self.moves = 0

    @property
    def piles(self):
        return [self.stock, self.waste, *self.foundations, *self.columns]

    def save(self):
        self.history.append(copy.deepcopy([p.cards for p in self.piles]))

    def undo(self):
        if self.history:
            for pile, cards in zip(self.piles, self.history.pop()):
                pile.cards = cards

    def draw(self):
        if not self.stock.cards and not self.waste.cards:
            return
        self.save()
        if self.stock.cards:
            card = self.stock.cards.pop()
            card.face_up = True
            self.waste.cards.append(card)
        else:
            self.stock.cards = self.waste.cards[::-1]
            self.waste.cards = []
            for card in self.stock.cards:
                card.face_up = False
        self.moves += 1

    def move(self, source, index, target):
        """Move source.cards[index:] onto target. Returns True if allowed."""
        moving = source.cards[index:]
        if (not moving or not moving[0].face_up or source is target or not target.accepts(moving)):
            return False
        self.save()
        target.cards.extend(moving)
        del source.cards[index:]
        if source in self.columns and source.top:
            source.top.face_up = True
        self.moves += 1
        return True

    def send_to_foundation(self, source, index):
        return any(self.move(source, index, f) for f in self.foundations)

    @property
    def won(self):
        return all(len(f.cards) == 13 for f in self.foundations)