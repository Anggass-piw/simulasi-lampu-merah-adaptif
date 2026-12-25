"""Bandingkan fixed-time vs Q-learning pada beberapa skenario kepadatan."""
import json
from pathlib import Path
from intersection_env import IntersectionEnv
from fixed_timer import FixedTimer
from qlearning_controller import QLearningController

ROOT = Path(__file__).resolve().parents[1]


def evaluate(policy, env, episodes=20):
    waits, queues = [], []
    for _ in range(episodes):
        s = env.reset()
        done = False
        while not done:
            a = policy(s, env.t)
            s, _, done, _ = env.step(a)
        waits.append(env.waiting_time / max(env.total_arrived, 1))
        queues.append(float(env.queues.sum()))
    return {"avg_wait_per_vehicle": sum(waits) / len(waits), "avg_final_queue": sum(queues) / len(queues)}


def run_benchmark(cfg=None):
    cfg = cfg or json.loads((ROOT / "configs/lanes.json").read_text())
    env_train = IntersectionEnv(rates=cfg["arrival_rates"], saturation=cfg["saturation"], horizon=cfg["horizon"], seed=0)
    ql = QLearningController(seed=0)
    ql.train(env_train, episodes=cfg["episodes"])
    env_eval = IntersectionEnv(rates=cfg["arrival_rates"], saturation=cfg["saturation"], horizon=cfg["horizon"], seed=1)
    timer = FixedTimer(cfg["green_steps"])
    fixed = evaluate(lambda s, t: timer.act(t), env_eval)
    adaptive = evaluate(lambda s, t: ql.act(s, explore=False), env_eval)
    return {"fixed_time": fixed, "q_learning": adaptive,
            "improvement_pct": round(100 * (fixed["avg_wait_per_vehicle"] - adaptive["avg_wait_per_vehicle"]) / fixed["avg_wait_per_vehicle"], 1)}


if __name__ == "__main__":
    res = run_benchmark()
    print("Fixed-time :", {k: round(v, 2) for k, v in res["fixed_time"].items()})
    print("Q-learning :", {k: round(v, 2) for k, v in res["q_learning"].items()})
    print("Perbaikan waktu tunggu (%):", res["improvement_pct"])
