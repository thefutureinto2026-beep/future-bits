import numpy as np

URL = "https://vincentarelbundock.github.io/Rdatasets/csv/datasets/faithful.csv"
_, x, y = np.loadtxt(URL, delimiter=",", skiprows=1, unpack=True)

w, b = 0.0, 0.0
lr = 0.03
for step in range(10000):
    error = w * x + b - y
    pull = 2 * error
    dw = np.mean(pull * x)
    db = np.mean(pull)
    w = w - lr * dw
    b = b - lr * db

print(f"{len(x)} eruptions: w = {w:.2f}, b = {b:.2f}")
print(f"4.5 min eruption -> {w * 4.5 + b:.1f} min wait")
