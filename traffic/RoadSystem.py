import tkinter as tk

class RoadSystem:
    def __init__(self, canvas: tk.Canvas):
        self.canvas = canvas
        self.width = int(canvas.cget("width"))
        self.height = int(canvas.cget("height"))

        self.horizon_y = self.height // 2
        self.vertical_x = self.width // 2
        self.road_half_width = 50
        self.stop_line_x = self.vertical_x - self.road_half_width
        self.minimum_follow_distance = 80

        self.traffic_system = None
        self.visual_light = None

        self._draw_infrastructure()

    def _draw_infrastructure(self):
        self.canvas.create_rectangle(
            0, self.horizon_y - self.road_half_width,
            self.width, self.horizon_y + self.road_half_width,
            fill="#555555", outline=""
        )
        self.canvas.create_line(
            0, self.horizon_y, self.width, self.horizon_y,
            fill="white", dash=(10, 10)
        )

        self.canvas.create_rectangle(
            self.vertical_x - self.road_half_width, 0,
            self.vertical_x + self.road_half_width, self.height,
            fill="#555555", outline=""
        )
        self.canvas.create_line(
            self.vertical_x, 0, self.vertical_x, self.height,
            fill="white", dash=(10, 10)
        )

        self.canvas.create_line(
            self.stop_line_x, self.horizon_y - self.road_half_width,
            self.stop_line_x, self.horizon_y,
            fill="white", width=4
        )

        self.canvas.create_rectangle(
            self.stop_line_x + 20, self.horizon_y - self.road_half_width - 35,
            self.stop_line_x + 40, self.horizon_y - self.road_half_width - 15,
            fill="#111111", outline="gray"
        )

        self.visual_light = self.canvas.create_oval(
            self.stop_line_x + 23, self.horizon_y - self.road_half_width - 32,
            self.stop_line_x + 37, self.horizon_y - self.road_half_width - 18,
            fill="#00FF00", outline=""
        )

    def update_light_color(self, color: str):
        if self.visual_light is not None:
            self.canvas.itemconfig(self.visual_light, fill=color)

    def get_traffic_status(self) -> dict:
        return {
            "stop_line_x": self.stop_line_x,
            "intersection_center": (self.vertical_x, self.horizon_y)
        }
