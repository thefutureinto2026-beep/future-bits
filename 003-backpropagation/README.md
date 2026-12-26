# 003 · Who Gets Blamed? Backpropagation in 10 Lines of Python

▶️ **Watch it on YouTube:** [Future Bits](https://www.youtube.com/@futurebits-y9d)

▶️ **Run it in your browser, no install:** [Open in Colab](https://colab.research.google.com/github/thefutureinto2026-beep/future-bits/blob/main/003-backpropagation/backpropagation.ipynb)

A network only sees its final mistake. Backpropagation carries the blame backwards, knob by knob, and finds every slope in one trip. This folder has the code from the video.

> **Spoiler:** the files here show the line that goes missing in the video. Watch first if you want to answer the question yourself.

## The network

Three knobs in a chain. Each one multiplies what it gets:

```
x = 2  ->  *w1  ->  h1  ->  *w2  ->  h2  ->  *w3  ->  y
```

| Symbol | Meaning | Value at the start |
|---|---|---|
| `x` | the input | 2 |
| `t` | the target | -6 |
| `w1, w2, w3` | the weights (knobs) | 0.5, 0.5, -2 |
| `y` | the network's answer | -1 |
| `blame` | how the loss changes at this point in the chain | 10 at the end |
| `lr` | the learning rate | 0.01 |

At every knob, two things happen: the knob takes its share of the blame, then passes the rest back through its own weight.

## Files

| File | What it does |
|---|---|
| [`01_slow_way.py`](01_slow_way.py) | Finds the slopes by nudging one knob at a time. Four runs for three knobs |
| [`02_backprop.py`](02_backprop.py) | Finds the same slopes with one trip forward and one trip back, then trains |
| [`03_missing_line.py`](03_missing_line.py) | The same code with one line missing. No error message, and no learning |
| [`backpropagation.ipynb`](backpropagation.ipynb) | All three in one notebook |

## Run it

No libraries needed.

```bash
python 01_slow_way.py
python 02_backprop.py
python 03_missing_line.py
```

Expected output of `02_backprop.py`:

```
step 0: loss 25.0
        slopes: dw1 = -20, dw2 = -20, dw3 = 5
step 1: loss 15.9281
step 2: loss 5.4096
step 3: loss 0.2787
step 4: loss 0.0043
```

Expected output of `03_missing_line.py`:

```
step      0: answer -1.00, loss 25.00
step      1: answer -0.66, loss 28.56
step      2: answer -0.41, loss 31.22
step      3: answer -0.25, loss 33.05
step      4: answer -0.15, loss 34.22
step      5: answer -0.09, loss 34.95
step     10: answer -0.01, loss 35.93
step 100000: answer 0.00, loss 36.00
```

## Your turn

1. In `02_backprop.py`, change `lr` to `0.001`. How many steps does it need now?
2. In `03_missing_line.py`, start with `w1 = 0.6` instead of `0.5`, and print every step up to 20. Does the answer still settle at zero?
3. Add a fourth knob to `02_backprop.py`. Which two lines do you need in the trip back?

## Good to know

- The slow way gives -19.996 and backpropagation gives -20. The nudge is small but not zero, so the slow way is an estimate. Comparing the two is called a **gradient check**.
- The broken version settles at "say zero" because `w1` and `w2` start equal. With other starting values it can fail in a different way.
- Real libraries such as PyTorch do the trip back for you.

## Source

[CS231n, Stanford: Backpropagation, Intuitions](https://cs231n.github.io/optimization-2/)
