# 002 · Can One Typo Fool a Line? Linear Regression

▶️ **Watch the video:** https://youtu.be/XwWI-vxSKoo

One missing digit, 88 typed as 8, bends the whole line. This folder has the code from the video, so you can run every fit yourself.

## The idea in two lines

```
prediction = w * x + b
loss = mean((prediction - y) ** 2)
```

| Symbol | Meaning |
|---|---|
| `x` | how long the eruption lasted (minutes) |
| `y` | how long the next wait was (minutes) |
| `w` | the slope of the line |
| `b` | where the line starts: its value at `x = 0` |
| `lr` | the learning rate: how big each step is |

The line is found with gradient descent, the same rule as in [video 001](../001-gradient-descent/). Now it updates two settings, `w` and `b`, instead of one.

## Files

| File | What it does |
|---|---|
| [`01_fit_line.py`](01_fit_line.py) | Fits a line to 12 real Old Faithful eruptions |
| [`02_typo.py`](02_typo.py) | Changes one 88 to 8, then compares squared error (power 2) with absolute error (power 1) |
| [`03_all_272.py`](03_all_272.py) | Fits the full dataset of 272 eruptions. Needs an internet connection |

## Run it

```bash
pip install numpy
python 01_fit_line.py
python 02_typo.py
python 03_all_272.py
```

Expected output of `02_typo.py`:

```
power 2, clean: w = 13.10, b = 29.00, 4.5 min -> 87.9 min
power 2, typo : w =  3.72, b = 52.65, 4.5 min -> 69.4 min
power 1, clean: w = 12.17, b = 32.07, 4.5 min -> 86.8 min
power 1, typo : w = 12.17, b = 32.07, 4.5 min -> 86.8 min
```

With squared error, one typo moves the prediction by more than 18 minutes. With absolute error, the line does not move.

## Your turn

1. In `02_typo.py`, change the typo from `8` to `78`. How far does the squared-error line move now?
2. Put the typo on a different dot, for example `typo[1]`. Does the line bend the same way?
3. In `01_fit_line.py`, change `lr` to `0.1`. What happens to `w` and `b`?

## Good to know

- The typo was added on purpose. The original value is 88.
- Absolute error resists one strange `y` value like this one, but it is not a fix for every kind of bad data. If a dot looks strange, check it first.
- The data is the Old Faithful dataset (`faithful` in R). `03_all_272.py` downloads it from the [Rdatasets](https://vincentarelbundock.github.io/Rdatasets/) collection, so there is no copy in this repository.
