SUITS = "♠♥♦♣"
NAMES = ["", "A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]

class Card:
    """One playing card."""

    def __init__(self, suit, rank):
        self.suit = suit
        self.rank = rank
        self.face_up = False

    @property
    def is_red(self):
        return self.suit in "♥♦"

    @property
    def label(self):
        return NAMES[self.rank] + self.suit
    