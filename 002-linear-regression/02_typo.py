import numpy as np

x = np.array([3.6, 1.8, 3.333, 2.283, 4.533, 2.883,
              4.7, 3.6, 1.95, 4.35, 1.833, 3.917])  # eruption (min)
y = np.array([79, 54, 74, 62, 85, 55,
              88, 85, 51, 85, 54, 84])              # next wait (min)


def fit(x, y, power, lr=0.03, steps=10000):
    w, b = 0.0, 0.0
    for step in range(steps):
        error = w * x + b - y
        if power == 2:
            pull = 2 * error         # slope of error ** 2
        else:
            pull = np.sign(error)    # slope of abs(error)
        w, b = w - lr * np.mean(pull * x), b - lr * np.mean(pull)
    return w, b


typo = y.copy()
typo[6] = 8                          # 88 -> 8, on purpose

for power in (2, 1):
    for name, waits in (("clean", y), ("typo", typo)):
        w, b = fit(x, waits, power)
        print(f"power {power}, {name:5}: w = {w:5.2f}, b = {b:5.2f}, "
              f"4.5 min -> {w * 4.5 + b:.1f} min")
