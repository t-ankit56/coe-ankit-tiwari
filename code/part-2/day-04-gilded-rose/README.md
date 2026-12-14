# Day 4 — Gilded Rose: refactoring legacy code safely

The Gilded Rose kata in Python. The steps are: pin down what the legacy `update_quality()` does with characterisation tests, refactor it in small steps with the tests green throughout, then add Conjured items test-first.

## Starting point

`gilded_rose.py` and `texttest_fixture.py` are copied unchanged from the Python folder of Emily Bache's [GildedRose-Refactoring-Kata](https://github.com/emilybache/GildedRose-Refactoring-Kata/tree/main/python). `GildedRoseRequirements.md` is the kata's requirements text. The kata's placeholder test (`test_foo`, which asserts `"fixme"`) is left out. The tests in `tests/` are written here.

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
