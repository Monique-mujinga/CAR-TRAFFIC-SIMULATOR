import tkinter as tk
from traffic.Simulation import Simulation


def main() -> None:
    root = tk.Tk()
    root.title("Traffic Management Simulation")
    root.geometry("820x620")

    canvas = tk.Canvas(root, width=800, height=600, bg="#333333")
    canvas.pack(padx=10, pady=10)

    Simulation(root, canvas)
    root.mainloop()


if __name__ == "__main__":
    main()
