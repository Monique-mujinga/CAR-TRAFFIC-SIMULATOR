import tkinter as tk
from .TrafficLight import TrafficLight

class TrafficLightSystem:
    def __init__(self, canvas: tk.Canvas, road_system=None):
        self.canvas = canvas
        self.road_system = road_system
        self.lights = {}
        self.phase_index = 0
        self.phases = [
            {"eastbound": "green", "southbound": "red"},
            {"eastbound": "yellow", "southbound": "red"},
            {"eastbound": "red", "southbound": "green"},
            {"eastbound": "red", "southbound": "yellow"}
        ]

        self._initialize_intersection_lights()
        self._apply_phase()

    def _initialize_intersection_lights(self):
        self.lights["eastbound"] = TrafficLight(self.canvas, x=320, y=190)
        self.lights["southbound"] = TrafficLight(self.canvas, x=460, y=220)

    def _apply_phase(self):
        phase = self.phases[self.phase_index]
        for direction, color in phase.items():
            self.lights[direction].set_color(color)

        if self.road_system is not None:
            self.road_system.update_light_color(phase["eastbound"])

    def update_lights(self):
        self.phase_index = (self.phase_index + 1) % len(self.phases)
        self._apply_phase()

    def get_light_status(self, direction: str) -> str:
        if direction in self.lights:
            return self.lights[direction].get_color()
        return "green"
        