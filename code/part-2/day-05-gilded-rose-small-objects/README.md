# Day 5 — Gilded Rose toward small objects

The Day 4 Gilded Rose, refactored once more after Sandi Metz's talk *All the Little Things*. Each item type becomes a small class that updates its own item, and a name-to-class lookup replaces the `if / elif` that chose between them.

## Starting point

A copy of the finished Day 4 project ([`day-04-gilded-rose`](../day-04-gilded-rose/), as merged in PR #12), committed unchanged as `1cb6463`. Day 4 stays untouched. The 23 Day 4 tests came across too, and they have not changed: they test only through `GildedRose(...).update_quality()`, so they keep passing however the inside is shaped.

The `Item` class must not be changed (a rule of the kata), so the small objects hold an `Item` rather than replace it.

## Setup

```bash
cd code/part-2/day-05-gilded-rose-small-objects
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Run

```bash
pytest -v                                        # all tests
pytest --cov --cov-report=term-missing           # branch coverage of gilded_rose.py
python texttest_fixture.py 30                    # print 30 days of the sample inventory
```

The plan followed step by step is in [small-objects-plan.md](small-objects-plan.md). Design decisions are in [NOTES.md](NOTES.md).

## Day 4 vs Sandi Metz

| | Day 4 | Sandi Metz |
| --- | --- | --- |
| Unit of behaviour | one function per item type | one class per item type |
| Choosing the behaviour | `if / elif` on the name inside `update_quality` | a lookup (name → class), with a default |
| Sulfuras | a guard clause (`continue`) | a class whose update does nothing |
| Adding Conjured | add a function **and** edit the `if / elif` | add a class and one lookup entry |
| Shared code | `_increase_quality` / `_decrease_quality` helpers | accepts some duplication and extracts only what is truly shared |

The smell left after Day 4: `update_quality` still branched on `item.name`, and every new item type meant editing that branch.

## Refactoring log

Each step is one commit, with all 23 tests green and the 30-day `texttest_fixture.py` output identical to a baseline saved before step 1.

| # | Commit | Smell | Refactoring | What changed |
| --- | --- | --- | --- | --- |
| 1 | `035e3a5` | No object owns the behaviour | Extract Class + Replace Function with Command | `InventoryItem` base (holds the item, quality helpers as methods) and `NormalItem`; `_update_normal_item` removed |
| 2 | `10d29ed` | same | Replace Function with Command | `AgedBrie`; `_update_aged_brie` removed |
| 3 | `0d3d6ee` | same | Replace Function with Command | `BackstagePass`; `_update_backstage_passes` removed |
| 4 | `fb46687` | same | Replace Function with Command | `ConjuredItem`; `_update_conjured_item` removed |
| 5 | `3b8f4e3` | Guard clause for a special case | Introduce Special Case | `Sulfuras`, whose `update()` does nothing; the `continue` removed |
| 6 | `ef66695` | Switch Statements | Replace Conditional with Polymorphism | `ITEM_CLASSES` dict and a small factory function that picks the class; the module-level quality helpers removed |
| 7 | `d39d26d` | Needless indirection | Inline Function | the factory's lookup moved into `update_quality`, and the factory removed |

`update_quality()` went from a guard clause plus a four-way `if / elif` on behaviour to a class lookup:

```python
def update_quality(self):
    for item in self.items:
        if item.name.startswith(CONJURED):
            item_class = ConjuredItem
        else:
            item_class = ITEM_CLASSES.get(item.name, NormalItem)
        item_class(item).update()
```

It picks the class, then tells the object to update itself. None of the item rules are in `GildedRose` any more.

## Adding an item type

A new item type now needs a new class and one entry in `ITEM_CLASSES`. `update_quality` does not change.

```python
ITEM_CLASSES = {
    SULFURAS: Sulfuras,
    AGED_BRIE: AgedBrie,
    BACKSTAGE_PASSES: BackstagePass,
}
```

The one conditional left is the Conjured check: Conjured items match by name prefix (Day 4's decision), which a dict lookup by exact name cannot do. Any name not in the dict is a normal item.

## Tests

The same 23 tests as Day 4, unchanged. Every branch is covered (`BrPart 0`). The one line not run is `Item.__repr__`, as on Day 4.

```
$ pytest --cov --cov-report=term-missing
Name             Stmts   Miss Branch BrPart  Cover   Missing
------------------------------------------------------------
gilded_rose.py      63      1     20      0    99%   100
------------------------------------------------------------
TOTAL               63      1     20      0    99%
23 passed in 0.01s
```
