# Day 4 — Gilded Rose: refactoring legacy code safely

The Gilded Rose kata in Python. The steps are: pin down what the legacy `update_quality()` does with characterisation tests, refactor it in small steps with the tests green throughout, then add Conjured items test-first.

## Starting point

`gilded_rose.py` started as an unchanged copy (commit `2580f7d`), and `texttest_fixture.py` is still one, from the Python folder of Emily Bache's [GildedRose-Refactoring-Kata](https://github.com/emilybache/GildedRose-Refactoring-Kata/tree/main/python). `GildedRoseRequirements.md` is the kata's requirements text. The kata's placeholder test (`test_foo`, which asserts `"fixme"`) is left out. The tests in `tests/` are written here.

The `Item` class must not be changed (a rule of the kata).

## Setup

```bash
cd code/part-2/day-04-gilded-rose
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Run

```bash
pytest -v                                        # all tests
pytest --cov --cov-report=term-missing           # branch coverage of gilded_rose.py
python texttest_fixture.py 10                    # print 10 days of the sample inventory
```

The plan followed step by step is in [gilded-rose-plan.md](gilded-rose-plan.md).

## Tests

23 tests in `tests/test_gilded_rose.py`, one behaviour each, built around a small `update(name, sell_in, quality)` helper that runs one day and returns the item.

- **19 characterisation tests**, written before any change to `gilded_rose.py`. They pin what the legacy code does, read from its branches: normal items (5), Aged Brie (4), Sulfuras (2) and Backstage passes (8). Every boundary has its own case: 11/10 and 6/5 days, 1/0 days, quality 49/50 and 1/0.
- **4 Conjured tests**, added test-first after the refactoring (see [Conjured items](#conjured-items)).

Coverage measures branches (`pyproject.toml`). Before the refactoring, and again now, every branch of the update logic is covered (`BrPart 0`). The one line not run is `Item.__repr__`, which is not update logic and must not be changed, so it was left uncovered.

```
$ pytest --cov --cov-report=term-missing
Name             Stmts   Miss Branch BrPart  Cover   Missing
------------------------------------------------------------
gilded_rose.py      57      1     26      0    99%   79
------------------------------------------------------------
TOTAL               57      1     26      0    99%
23 passed in 0.02s
```

### Checking the tests can fail

Before refactoring, the legacy code was broken on purpose in four places and restored with `git checkout` after each run (nothing committed):

| Break | Tests that failed |
| --- | --- |
| Backstage 10-day boundary: `sell_in < 11` → `< 10` | 1: `gain_two_quality_ten_days_out` |
| Normal item drop: `quality - 1` → `quality - 2` | 4: every normal-item test except quality already 0 |
| Quality cap: `quality < 50` → `<= 50` | 1: `aged_brie_quality_never_rises_above_fifty` |
| Sulfuras no longer exempt from the sell-in countdown | 2: both Sulfuras tests |

These runs used `PYTHONDONTWRITEBYTECODE=1` and a cleared `__pycache__`: two same-size edits within one second otherwise let Python reuse the stale compiled file and report the wrong failures.

## Refactoring log

Each step is one commit, tests green before it, with the smell and the refactoring (names from Fowler's catalogue) in the message.

| # | Commit | Smell | Refactoring | What changed |
| --- | --- | --- | --- | --- |
| 1 | `29117d8` | Magic strings | Replace Magic Literal | `AGED_BRIE`, `BACKSTAGE_PASSES`, `SULFURAS` constants |
| 2 | `85ccff7` | Duplicated conditional | Extract Function | `_increase_quality` / `_decrease_quality` enforce 50 and 0 in one place |
| 3 | `3e8d2e1` | Deep nesting | Replace Nested Conditional with Guard Clauses | one `if item.name == SULFURAS: continue` replaces three `!= SULFURAS` checks |
| 4a | `69573c4` | Long method | Extract Function | `_update_aged_brie` |
| 4b | `db575ae` | Long method | Extract Function | `_update_backstage_passes` |
| 4c | `27f1047` | Long method | Extract Function + Decompose Conditional | `_update_normal_item`; the loop becomes one `if / elif / else` by item name |

`update_quality()` went from a 30-line loop nested up to six levels with negated checks to a guard clause plus a four-way dispatch, with one short function per item type.

Turning item types into small classes (Replace Conditional with Polymorphism) is left for Day 5.

## Conjured items

Rule: "Conjured items degrade in Quality twice as fast as normal items."

**Decision:** an item is Conjured if its name starts with `"Conjured"` (`CONJURED` constant, `item.name.startswith(CONJURED)`), so the kata's `"Conjured Mana Cake"` matches and other Conjured items would too.

| Commit | Step | Case |
| --- | --- | --- |
| `e52a272` | red | (5, 10) → (4, 8); failed with `(4, 9)` |
| `ec0f70a` | green | `_update_conjured_item` drops quality twice |
| `08d15ad` | red | (0, 10) → (-1, 6); failed with `(-1, 8)` |
| `1290dfb` | green | drops twice more after the sell date |
| `6cbfdde` | pin | (5, 1) → (4, 0); passed on first run |
| `e4b9c06` | pin | (0, 3) → (-1, 0); passed on first run |

The last two passed straight away because `_decrease_quality` already stops at 0. They are kept to pin the floor, and their commit messages say so.

`_update_conjured_item` and `_update_normal_item` differ only in how many times quality drops. Merging them into one function with a rate was considered and not done.
