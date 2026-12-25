"""Kontroler lampu adaptif berbasis tabular Q-learning."""
from collections import defaultdict
import numpy as np


class QLearningController:
    def __init__(self, n_actions=4, alpha=0.15, gamma=0.95, epsilon=1.0,
                 epsilon_min=0.05, epsilon_decay=0.995, seed=0):
        self.n_actions = n_actions
        self.alpha, self.gamma = alpha, gamma
        self.epsilon, self.epsilon_min, self.epsilon_decay = epsilon, epsilon_min, epsilon_decay
        self.q = defaultdict(float)
        self.rng = np.random.default_rng(seed)

    def act(self, state, explore=True):
        if explore and self.rng.random() < self.epsilon:
            return int(self.rng.integers(self.n_actions))
        vals = [self.q[(state, a)] for a in range(self.n_actions)]
        return int(np.argmax(vals))

    def update(self, s, a, r, s2, done):
        target = r if done else r + self.gamma * max(self.q[(s2, b)] for b in range(self.n_actions))
        self.q[(s, a)] += self.alpha * (target - self.q[(s, a)])

    def train(self, env, episodes=150, verbose=False):
        history = []
        for ep in range(episodes):
            s = env.reset(); total = 0.0
            for _ in range(env.horizon):
                a = self.act(s, explore=True)
                s2, r, done, _ = env.step(a)
                self.update(s, a, r, s2, done)
                s, total = s2, total + r
                if done:
                    break
            self.epsilon = max(self.epsilon_min, self.epsilon * self.epsilon_decay)
            history.append(total)
            if verbose and (ep + 1) % 25 == 0:
                print(f"episode {ep+1}: reward={total:.1f}, epsilon={self.epsilon:.3f}")
        return history
