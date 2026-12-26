# The same code with one line missing. Nothing crashes. It just never learns.
x, t, lr = 2, -6, 0.01
w1, w2, w3 = 0.5, 0.5, -2

for step in range(100001):
    h1 = w1 * x
    h2 = w2 * h1
    y = w3 * h2
    if step in (0, 1, 2, 3, 4, 5, 10, 100000):
        print(f"step {step:>6}: answer {y + 0.0:.2f}, loss {(y - t) ** 2:.2f}")
    blame = 2 * (y - t)
    dw3 = blame * h2
    # missing: blame = blame * w3
    dw2 = blame * h1
    blame = blame * w2
    dw1 = blame * x
    w1, w2, w3 = w1 - lr * dw1, w2 - lr * dw2, w3 - lr * dw3
