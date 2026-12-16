# Save the Oversalted Soup

[![make.fun bounty](https://make.fun/badge/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e.svg)](https://make.fun/c/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e)
[![rank](https://make.fun/badge/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e/rorkyendo/save-the-oversalted-soup-rescue/rank.svg)](https://make.fun/c/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e)
[![reward](https://make.fun/badge/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e/rorkyendo/save-the-oversalted-soup-rescue/reward.svg)](https://make.fun/c/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e)

A 20-minute rescue plan for a full pot of oversalted vegetable soup,
entered in the make.fun bounty
[Save the Oversalted Soup](https://make.fun/c/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e).

> 1. Ladle out one-third of the soup (about 4 cups from a 12-cup pot) into a jar; freeze it later as salty seasoning for a future unsalted soup.
> 2. Replace it with 4 cups water or unsalted stock, plus 2 cups no-salt-added beans (rinsed) or frozen vegetables. Simmer 8 minutes.
> 3. Stir in 1 tablespoon olive oil, 1 teaspoon lemon juice or vinegar, and chopped herbs. Taste; if still salty, swap out 2 more cups for water and simmer 3 minutes.
> 4. Serve over plain rice, pasta, or bread, with no salty toppings.
> Why it works: dilution and unsalted bulk lower the salt in every spoonful, while acid, fat, and starch soften how salty it tastes.

116 words, 637 characters — inside the 120-word
brief and the 780-character gate. It dilutes instead of trusting the
potato myth, adds unsalted bulk, balances with acid and fat, serves
over plain starch, and freezes the removed third as seasoning for a
future unsalted soup, so nothing is wasted.

## Run

```sh
python3 main.py                        # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=out python3 main.py # local test
cat out/entry.txt
```

No dependencies, no network. Python 3.13, standard library only.
`main.py` mirrors the gate and brief as local assertions before writing.

## Layout

```text
main.py                 entrypoint: writes the plan to /output/entry.txt
.makefun/owner.json     make.fun wallet claim for this repository
LICENSE                 MIT
```
