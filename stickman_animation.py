"""Simple stickman walk animation using tkinter."""

from __future__ import annotations

import math
import tkinter as tk


class StickmanAnimation:
    """Animate a stickman walking in place."""

    def __init__(self) -> None:
        self.root = tk.Tk()
        self.root.title("Stickman Animation")
        self.canvas = tk.Canvas(self.root, width=700, height=350, bg="white")
        self.canvas.pack()

        self.frame = 0
        self.running = True

        self.root.bind("<space>", self.toggle_animation)
        self.root.bind("<Escape>", lambda _event: self.root.destroy())

    def toggle_animation(self, _event: tk.Event[tk.Misc]) -> None:
        """Pause or resume animation with space key."""
        self.running = not self.running

    def draw_ground(self) -> None:
        self.canvas.create_line(0, 280, 700, 280, fill="#555", width=2)

    def draw_stickman(self, x: float, y: float, phase: float) -> None:
        """Draw the stickman using oscillating arm and leg positions."""
        head_r = 20
        body_len = 70
        arm_len = 45
        leg_len = 55

        hip_y = y + body_len
        shoulder_y = y + 20

        arm_swing = math.sin(phase) * 20
        leg_swing = math.sin(phase) * 25

        # Head and body
        self.canvas.create_oval(x - head_r, y - head_r, x + head_r, y + head_r, width=3)
        self.canvas.create_line(x, y + head_r, x, hip_y, width=3)

        # Arms
        self.canvas.create_line(
            x,
            shoulder_y,
            x + arm_len * math.cos(math.radians(55 + arm_swing)),
            shoulder_y + arm_len * math.sin(math.radians(55 + arm_swing)),
            width=3,
        )
        self.canvas.create_line(
            x,
            shoulder_y,
            x + arm_len * math.cos(math.radians(125 - arm_swing)),
            shoulder_y + arm_len * math.sin(math.radians(125 - arm_swing)),
            width=3,
        )

        # Legs
        self.canvas.create_line(
            x,
            hip_y,
            x + leg_len * math.cos(math.radians(70 + leg_swing)),
            hip_y + leg_len * math.sin(math.radians(70 + leg_swing)),
            width=3,
        )
        self.canvas.create_line(
            x,
            hip_y,
            x + leg_len * math.cos(math.radians(110 - leg_swing)),
            hip_y + leg_len * math.sin(math.radians(110 - leg_swing)),
            width=3,
        )

    def animate(self) -> None:
        if self.running:
            self.canvas.delete("all")
            self.draw_ground()
            phase = self.frame * 0.22
            self.draw_stickman(350, 120, phase)
            self.frame += 1

        self.root.after(30, self.animate)

    def run(self) -> None:
        self.animate()
        self.root.mainloop()


if __name__ == "__main__":
    StickmanAnimation().run()
