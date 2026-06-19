import tkinter as tk
from traffic.RoadSystem import RoadSystem
from traffic.TrafficLightSystem import TrafficLightSystem
from traffic.car import Car


class Simulation:
    def __init__(self, root: tk.Tk, canvas: tk.Canvas):
        self.root = root
        self.canvas = canvas

        self.road_system = RoadSystem(canvas)
        self.traffic_system = TrafficLightSystem(canvas, self.road_system)
        self.road_system.traffic_system = self.traffic_system

        self.cars = []
        self.generateRandomly4CarsEachSecondInEachDirection(5)

        self.light_cycle_delay = 3000
        self._schedule_light_cycle()
        self._update_frame()

    def generateRandomly4CarsEachSecondInEachDirection(self, numberOfCars):
        spacing = 180
        for index in range(numberOfCars):
            car = Car(self.canvas, self.road_system)
            car.x = -index * spacing
            car.canvas.coords(
                car.sprite_id,
                car.x, car.y,
                car.x + car.width, car.y + car.height
            )
            car.move()
            self.cars.append(car)

    def _schedule_light_cycle(self):
        self.traffic_system.update_lights()
        self.root.after(self.light_cycle_delay, self._schedule_light_cycle)

    def _update_frame(self):
        sorted_cars = sorted(self.cars, key=lambda car: car.x, reverse=True)
        for index, car in enumerate(sorted_cars):
            leading_car = sorted_cars[index - 1] if index > 0 else None
            car.update(leading_car=leading_car)
        self.root.after(16, self._update_frame)
