import tkinter as tk

class TimerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Timer")

        self.remaining = 60
        self.running = False
        self.after_id = None

        self.label = tk.Label(
            root,
            text=self.format_time(),
            font=("Ariel", 40)
        )
        self.label.pack(padx=20, pady=20)

        buttons = tk.Frame(root)
        buttons.pack()

        tk.Button(buttons, text="Start", command=self.start).pack(
            side="left", padx=5
        )
        tk.Button(buttons, text="Pause", command=self.pause).pack(
            side="left", padx=5
        )
        tk.Button(buttons, text="Reset", command=self.reset).pack(
            side="left", padx=5
        )

    def format_time(self):
        minutes, seconds = divmod(self.remaining, 60)
        return f"{minutes:02d}:{seconds:02d}"

    def start(self):
        if not self.running and self.remaining > 0:
            self.running = True
            self.tick()

    def tick(self):
        if self.running and self.remaining > 0:
            self.remaining -= 1
            self.label.config(text=self.format_time())

            self.after_id = self.root.after(1000, self.tick)

        elif self.remaining == 0:
            self.running = False
            self.label.config(text="Time's up")

    def pause(self):
        self.running = False

        if self.after_id is not None:
            self.root.after_cancel(self.after_id)
            self.after_id = None


    def reset(self):
        self.pause()
        self.remaining = 60
        self.label.config(text=self.format_time())

root = tk.Tk()
app = TimerApp(root)
root.mainloop()