import numpy as np

# 12 real Old Faithful eruptions
x = np.array([3.6, 1.8, 3.333, 2.283, 4.533, 2.883,
              4.7, 3.6, 1.95, 4.35, 1.833, 3.917])  # eruption (min)
y = np.array([79, 54, 74, 62, 85, 55,
              88, 85, 51, 85, 54, 84])              # next wait (min)

w, b = 0.0, 0.0
lr = 0.03
for step in range(10000):
    error = w * x + b - y      # how wrong is each dot?
    pull = 2 * error           # slope of error ** 2
    dw = np.mean(pull * x)
    db = np.mean(pull)
    w = w - lr * dw
    b = b - lr * db

print(f"w = {w:.2f}, b = {b:.2f}")
print(f"4.5 min eruption -> {w * 4.5 + b:.1f} min wait")
