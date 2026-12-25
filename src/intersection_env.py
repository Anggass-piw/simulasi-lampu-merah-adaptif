"""Lingkungan simulasi simpang empat untuk kontrol lampu lalu lintas."""
import numpy as np


class IntersectionEnv:
    def __init__(self, rates=(0.95, 0.70, 0.85, 0.75), saturation=2, horizon=200, seed=0):
        self.rates = np.asarray(rates, dtype=float)
        self.saturation = saturation
        self.horizon = horizon
        self.rng = np.random.default_rng(seed)

    def reset(self):
        self.queues = np.zeros(4, dtype=int)
        self.waiting_time = 0.0
        self.t = 0
        self.total_arrived = 0
        self.total_served = 0
        return self.state()

    def state(self):
        return tuple(int(min(q // 3, 5)) for q in self.queues)

    def step(self, action):
        arrivals = self.rng.poisson(self.rates)
        self.queues += arrivals
        self.total_arrived += int(arrivals.sum())
        green = min(int(self.queues[action]), self.saturation)
        self.queues[action] -= green
        self.total_served += green
        self.waiting_time += float(self.queues.sum())
        self.t += 1
        reward = -float(self.queues.sum()) - 0.05 * float(self.queues.max())
        done = self.t >= self.horizon
        return self.state(), reward, done, {"queues": self.queues.copy(), "served": green}
