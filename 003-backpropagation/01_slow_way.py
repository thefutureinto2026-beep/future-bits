# The slow way: nudge one knob, run the whole network again, watch the loss.
x, t = 2, -6                      # input and target
w = [0.5, 0.5, -2]                # three knobs
nudge = 0.001
runs = 0


def loss(w):
    global runs
    runs += 1
    y = w[0] * x * w[1] * w[2]
    return (y - t) ** 2


start = loss(w)
for i in range(3):
    moved = list(w)
    moved[i] += nudge
    slope = (loss(moved) - start) / nudge
    print(f"slope of w{i + 1} = {slope:.3f}")

print(f"runs of the network: {runs}")
