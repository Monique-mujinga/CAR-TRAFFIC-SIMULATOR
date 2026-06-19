import tkinter as tk
import random

class Car:
    def __init__(self, canvas: tk.Canvas, road_system):
        self.canvas = canvas
        self.road_system = road_system

        self.color = random.choice(["#FF3333", "#3357FF", "#33FF57", "#F3FF33", "#FF33F3"])
        self.width = 40
        self.height = 20
        self.top_speed = 5

        self.speed = 0
        self.is_moving = False
        self.direction = "right"

        self.x = 10
        self.y = self.road_system.horizon_y - self.height - 5

        self.sprite_id = self.canvas.create_rectangle(
            self.x, self.y,
            self.x + self.width, self.y + self.height,
            fill=self.color, outline="white", width=1
        )

    def move(self):
        self.speed = self.top_speed
        self.is_moving = True

    def stop(self):
        self.speed = 0
        self.is_moving = False

    def change_direction(self, center_x, center_y):
        self.direction = random.choice(["right", "up", "down"])

        if self.direction == "right":
            self.width, self.height = 40, 20
            self.y = self.road_system.horizon_y - self.height - 5
        elif self.direction == "up":
            self.width, self.height = 20, 40
            self.x = center_x - self.width - 5
            self.y = center_y - self.height
        elif self.direction == "down":
            self.width, self.height = 20, 40
            self.x = center_x + 5
            self.y = center_y

    def update(self, leading_car=None):
        env = self.road_system.get_traffic_status()
        light_color = self.road_system.traffic_system.get_light_status("eastbound")
        center_x, center_y = env["intersection_center"]

        if self.direction == "right":
            distance_to_stop_line = env["stop_line_x"] - (self.x + self.width)
            too_close_to_light = 0 <= distance_to_stop_line <= 20
            should_stop_for_light = light_color in ["red", "yellow"] and too_close_to_light
            if should_stop_for_light:
                self.stop()
            elif light_color == "green" and not self.is_moving:
                self.move()

            if leading_car is not None and leading_car.direction == "right":
                gap = leading_car.x - (self.x + self.width)
                if gap < self.road_system.minimum_follow_distance:
                    self.stop()
                    self.x = leading_car.x - self.width - self.road_system.minimum_follow_distance

        if self.direction == "right" and abs((self.x + self.width // 2) - center_x) <= self.top_speed:
            self.change_direction(center_x, center_y)

        if self.is_moving:
            if self.direction == "right":
                self.x += self.speed
            elif self.direction == "up":
                self.y -= self.speed
            elif self.direction == "down":
                self.y += self.speed

        self.canvas.coords(
            self.sprite_id,
            self.x, self.y,
            self.x + self.width, self.y + self.height
        )

        canvas_w = int(self.canvas.cget("width"))
        canvas_h = int(self.canvas.cget("height"))
        if self.x > canvas_w or self.y > canvas_h or self.y < -50:
            self.width, self.height = 40, 20
            self.direction = "right"
            self.x = 10
            self.y = self.road_system.horizon_y - self.height - 5
            self.move()
