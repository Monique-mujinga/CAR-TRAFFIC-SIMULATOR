import tkinter as tk

class TrafficLight:
    def __init__(self, canvas: tk.Canvas, x: int, y: int):
        self.canvas = canvas
        self.x = x
        self.y = y
        self.states = ["green", "yellow", "red"]
        self.current_index = 0
        self.color = self.states[self.current_index]

        self.body_id = None
        self.lamp_id = None
        self._draw()

    def _draw(self):
        self.body_id = self.canvas.create_rectangle(
            self.x, self.y,
            self.x + 20, self.y + 40,
            fill="#1a1a1a", outline="#444444", width=2
        )
        self.lamp_id = self.canvas.create_oval(
            self.x + 3, self.y + 10,
            self.x + 17, self.y + 24,
            fill=self.color, outline=""
        )

    def change_phase(self):
        self.current_index = (self.current_index + 1) % len(self.states)
        self.color = self.states[self.current_index]
        self.canvas.itemconfig(self.lamp_id, fill=self.color)

    def set_color(self, color: str):
        if color in self.states:
            self.color = color
        else:
            self.color = "red"
        self.canvas.itemconfig(self.lamp_id, fill=self.color)

    def get_color(self) -> str:
        return self.color
