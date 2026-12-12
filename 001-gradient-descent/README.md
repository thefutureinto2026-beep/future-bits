# 001 · Gradient Descent: How AI Learns

▶️ **Watch the video:** https://youtu.be/THr-mbs8fps

Change one number, and an AI either learns or explodes. This folder has the code from the video, so you can run every number you saw on screen.

## The one line of math

```
w = w - lr * dL/dw
```

| Symbol | Meaning |
|---|---|
| `w` | the setting the model is learning (the shower tap in the video) |
| `L(w)` | the loss: how wrong the model is |
| `dL/dw` | the slope of the loss at `w` |
| `lr` | the learning rate: how big each step is (often written η) |

Example used in the video: `L(w) = (w - 3)^2`, so `dL/dw = 2(w - 3)`. Start at `w = 7` with `lr = 0.25`.

## Files

| File | What it does |
|---|---|
| [`gradient_descent.py`](gradient_descent.py) | The 10-line example. Prints `[7. 5. 4. 3.5 3.25]` |
| [`learning_rate_experiment.py`](learning_rate_experiment.py) | Same problem with three learning rates: 0.01 takes 297 steps, 0.25 takes 9, 1.1 explodes. Add `--plot` for a chart |
| [`pytorch_sgd.py`](pytorch_sgd.py) | The same update rule with `torch.optim.SGD` |

## Run it

```bash
pip install numpy matplotlib
python gradient_descent.py
python learning_rate_experiment.py --plot
```

Expected output of the experiment:

```
lr = 0.01  converged in 297 steps (w = 3.0099)
lr = 0.25  converged in 9 steps (w = 3.0078)
lr = 1.1   diverged: w = 7, -1.8, 8.76, -3.912, 11.29, ...
```

## Your turn

1. In `gradient_descent.py`, change `lr` to `0.01`, then to `1.1`. What happens to `w`?
2. With `lr = 0.01`, change `range(4)` to `range(297)`. How close does `w` get to 3?
3. Find the largest learning rate that still converges for this loss. (Hint: try values between 0.9 and 1.1.)

## Good to know

- One setting (`w`) keeps every step visible. Real models have millions of settings, but each step uses the same rule.
- Gradient descent finds *a* valley, not always the lowest one.
- In practice, training often uses mini-batch SGD, which estimates the slope from small batches of data.
