"""Future Bits #001: Gradient Descent - How AI Learns
The 10-line example from the video.

Loss:        L(w) = (w - 3)**2
Slope:       dL/dw = 2 * (w - 3)
Update rule: w = w - lr * dL/dw
"""
import numpy as np

def grad(w):                 # derivative of L(w) = (w - 3)**2
    return 2 * (w - 3)

w = 7.0                      # starting guess
lr = 0.25                    # learning rate
history = [w]
for step in range(4):
    w = w - lr * grad(w)     # the update rule
    history.append(w)

print(np.array(history))     # [7.   5.   4.   3.5  3.25]
