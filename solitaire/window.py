import tkinter as tk

from game import Game

W, H, GAP = 80, 112, 12


class Window:
    """Draws the game and turns clicks into moves."""

    def __init__(self, root):
        root.title("Solitaire")
        bar = tk.Frame(root)
        bar.pack(fill="x")
        tk.Button(bar, text="New game", command=self.new_game).pack(side="left")
        tk.Button(bar, text="Undo", command=self.undo).pack(side="left")
        self.status = tk.Label(bar)
        self.status.pack(side="right")
        self.canvas = tk.Canvas(root, width=7 * (W + GAP) + GAP, height = 650, bg="#1f4e5f", highlightthickness=0)
        self.canvas.pack()
        self.canvas.bind("<Button-1>", self.click)
        self.new_game()

    def new_game(self):
        self.game = Game()
        self.selected = None
        self.draw()

    def undo(self):
        self.game.undo()
        self.selected = None
        self.draw()

    def position(self, number):
        """Top-left corner of a pile, in the order of game.piles."""
        if number < 6:
            slot = number if number < 2 else number + 1
            return GAP + slot * (W + GAP), GAP
        return GAP + (number - 6) * (W + GAP), H + 3 * GAP

    def draw(self):
        self.canvas.delete("all")
        self.areas= [] # (x, y, pile, card index)
        for number, pile in enumerate(self.game.piles):
            x, y = self.position(number)
            self.canvas.create_rectangle(x, y, x + W, y + H, outline="white", dash=(4,2))
            self.areas.append((x, y, pile, -1))
            for index, card in enumerate(pile.cards):
                if number < 6 and index < len(pile.cards) - 1:
                    continue
                self.draw_card(x, y, card, pile, index)
                self.areas.append((x, y, pile, index))
                if number >= 6:
                    y += 26 if card.face_up else 10
        text = "You win!" if self.game.won else f"Moves: {self.game.moves}"
        self.status.config(text=text)

    def draw_card(self, x, y, card, pile, index):
        chosen = (self.selected and self.selected[0] is pile and index >= self.selected[1])
        self.canvas.create_rectangle(
            x, y, x + W, y + H, fill="white" if card.face_up else "#8c2f39",
            outline="#f2c14e" if chosen else "black", width=4 if chosen else 1)
        if card.face_up:
            color = "#b3122e" if card.is_red else "black"
            self.canvas.create_text(x + 6, y + 4, text=card.label, anchor="nw", fill=color, font=("Arial", 14, "bold"))
            self.canvas.create_text(x + W / 2, y + 70, text=card.suit, fill=color, font=("Arial", 36))

    def click(self, event):
        # Search from the topmost card downward
        for x, y, pile, index in reversed(self.areas):
            if x <= event.x <= x + W and y <= event.y <= y + H:
                self.handle(pile, index)
                self.draw()
                return

    def handle(self, pile, index):
        if pile is self.game.stock:
            self.game.draw()
            self.selected = None
            return
        if self.selected:
            source, start = self.selected
            self.selected = None
            if source is pile and start == index:
                self.game.send_to_foundation(source, start)
                return
            if self.game.move(source, start, pile):
                return
        if index >= 0 and pile.cards[index].face_up:
                self.selected = (pile, index)