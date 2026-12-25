"""Proses kedatangan kendaraan (Poisson) dengan profil jam sibuk."""
import numpy as np


def arrival_rate(step, base_rate, peak_factor=1.6, period=120):
    return base_rate * (1 + (peak_factor - 1) * max(0.0, np.sin(2 * np.pi * step / period)))


def sample_arrivals(rng, rates):
    """Jumlah kendaraan yang datang per pendekat pada satu langkah waktu."""
    return rng.poisson(rates)


if __name__ == "__main__":
    rng = np.random.default_rng(1)
    print("laju detik 0:", round(arrival_rate(0, 1.0), 2), "| puncak:", round(arrival_rate(30, 1.0), 2))
    print("contoh kedatangan:", sample_arrivals(rng, [1.0, 0.8, 0.9, 0.7]))
