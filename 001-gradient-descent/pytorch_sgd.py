"""Future Bits #001: the same update rule with PyTorch.

torch.optim.SGD with default settings (no momentum) applies
w = w - lr * dL/dw, exactly like the NumPy version.
Needs:  pip install torch
"""
import torch

w = torch.tensor(7.0, requires_grad=True)
optimizer = torch.optim.SGD([w], lr=0.25)

history = [w.item()]
for step in range(4):
    optimizer.zero_grad()
    loss = (w - 3) ** 2      # L(w) = (w - 3)^2
    loss.backward()          # computes dL/dw = 2(w - 3)
    optimizer.step()         # w = w - lr * dL/dw
    history.append(w.item())

print(history)               # [7.0, 5.0, 4.0, 3.5, 3.25]
