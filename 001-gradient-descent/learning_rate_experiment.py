"""Future Bits #001: the "change one number" experiment.

Same problem, same start (w = 7), three learning rates:
  lr = 0.01 -> too small: crawls toward the minimum (297 steps)
  lr = 0.25 -> just right: 9 steps
  lr = 1.1  -> too big: every step overshoots further, w explodes

"Done" means w is within 0.01 of the minimum at w = 3.
Run:  python learning_rate_experiment.py          (text only)
      python learning_rate_experiment.py --plot   (also draws a chart, needs matplotlib)
"""
import sys

TARGET = 3.0      # minimum of L(w) = (w - 3)**2
TOLERANCE = 0.01
MAX_STEPS = 1000


def loss(w):
    return (w - TARGET) ** 2


def grad(w):
    return 2 * (w - TARGET)


def run(lr, w=7.0, max_steps=MAX_STEPS):
    """Run gradient descent and return the list of w values."""
    history = [w]
    for _ in range(max_steps):
        if abs(w - TARGET) < TOLERANCE:
            break
        w = w - lr * grad(w)
        history.append(w)
        if abs(w) > 1e6:          # stop once it has clearly exploded
            break
    return history


def main():
    results = {}
    for lr in (0.01, 0.25, 1.1):
        h = run(lr)
        results[lr] = h
        steps = len(h) - 1
        if abs(h[-1] - TARGET) < TOLERANCE:
            print(f"lr = {lr:<5} converged in {steps} steps (w = {h[-1]:.4f})")
        else:
            first = ", ".join(f"{x:.4g}" for x in h[:5])
            print(f"lr = {lr:<5} diverged: w = {first}, ... (loss after {steps} steps: {loss(h[-1]):.3g})")

    if "--plot" in sys.argv:
        import matplotlib.pyplot as plt
        fig, ax = plt.subplots(figsize=(8, 4.5))
        for lr, h in results.items():
            ax.plot(h[:40], marker="o", markersize=3, label=f"lr = {lr}")
        ax.axhline(TARGET, color="gray", linestyle="--", linewidth=1, label="minimum (w = 3)")
        ax.set_ylim(-15, 20)
        ax.set_xlabel("step")
        ax.set_ylabel("w")
        ax.set_title("Same problem, one number changed: the learning rate")
        ax.legend()
        plt.tight_layout()
        plt.show()


if __name__ == "__main__":
    main()
