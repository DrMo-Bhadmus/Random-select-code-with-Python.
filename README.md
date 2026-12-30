# Random winner picker

I wrote this script to pick a winner for an NFT giveaway with more than 100 applicants. The five sample IDs in [Random picker.py](./Random%20picker.py) let you try the draw without anyone’s personal details.

## Run a draw

Download the script, open a terminal in its folder and run it with Python 3. It uses only the standard library.

```sh
python "Random picker.py"
```

On Windows you can also use `py -3 "Random picker.py"`.

One possible result is `Congratulations, player 3!`

## How the draw works

[`random.choice`](https://docs.python.org/3/library/random.html#random.choice) selects one list position. With five unique entries, each has a 1 in 5 chance. If one ID appears twice in a list of five, its chance rises to 2 in 5.

To run your own example, replace `players` with a nonempty list of anonymous IDs. Each run is independent, so the same winner can appear again.

[GPL-3.0 licence](./LICENSE)

---

[First commit · 2021-11-23](https://github.com/DrMo-Bhadmus/Random-select-code-with-Python./commit/ad53f62ad6426591011d725c149b5fed9c616afc) · [Commit history](https://github.com/DrMo-Bhadmus/Random-select-code-with-Python./commits/main/)
