# Backpropagation: one trip forward, one trip back, every slope.
x, t, lr = 2, -6, 0.01
w1, w2, w3 = 0.5, 0.5, -2

for step in range(5):
    h1 = w1 * x
    h2 = w2 * h1
    y = w3 * h2
    print(f"step {step}: loss {round((y - t) ** 2, 4)}")
    blame = 2 * (y - t)
    dw3 = blame * h2
    blame = blame * w3            # the lens I forgot
    dw2 = blame * h1
    blame = blame * w2
    dw1 = blame * x
    w1, w2, w3 = w1 - lr * dw1, w2 - lr * dw2, w3 - lr * dw3
    if step == 0:
        print(f"        slopes: dw1 = {dw1:.0f}, dw2 = {dw2:.0f}, dw3 = {dw3:.0f}")
