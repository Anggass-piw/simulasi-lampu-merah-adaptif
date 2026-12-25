"""Kontroler lampu lalu lintas waktu tetap (fixed-time)."""


class FixedTimer:
    def __init__(self, green_steps=15):
        self.green_steps = green_steps

    def act(self, step, state=None):
        return (step // self.green_steps) % 4
