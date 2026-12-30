class Pile:
    """A stack of cards. By default nothing can be placed on it."""

    def __init__(self, cards=None):
        self.cards = cards or []

    @property
    def top(self):
        return self.cards[-1] if self.cards else None

    def accepts(self, moving):
        return False


class Foundation(Pile):
    """Builds up from Ace to King in 1 suit."""

    def accepts(self, moving):
        if len(moving) != 1:
            return False
        card = moving[0]
        if self.top is None:
            return card.rank == 1
        return card.suit == self.top.suit and card.rank == self.top.rank + 1

class Column(Pile):
    """Builds down in alternating colors."""

    def accepts(self, moving):
        card = moving[0]
        if self.top is None:
            return card.rank == 13
        return (self.top.face_up and card.is_red != self.top.is_red 
                and card.rank == self.top.rank - 1)