# Day 4 — Gilded Rose, step by step

## Context

Part 2, Day 4 of the RevSpring K1 planner: "Refactoring Legacy Code Safely". The legacy code is committed unchanged on `feature/part-2-day-04-gilded-rose` (`code/part-2/day-04-gilded-rose/gilded_rose.py`), with pytest and branch coverage configured and `tests/` empty.

The planner's criteria, which this guide maps onto:
1. Explains what refactoring is and is not
2. Writes characterisation tests before changing code
3. Refactors in small steps with tests green throughout
4. Names the smell and refactoring for each step
5. Adds a feature test-first to cleaned code

Ground rules for the whole day:
- Never change `gilded_rose.py` until Phase 1 is done.
- Never change the `Item` class (kata rule).
- Run `pytest` after every edit. Commit after every green run.
- Characterisation tests pin what the code **does**, not what the requirements say. If they differ, the test follows the code.

Work from `code/part-2/day-04-gilded-rose` with `source venv/bin/activate`.

---

## Phase 1 — Characterisation tests (`tests/test_gilded_rose.py`)

**Step 1.1 — A helper.** One small function so each test is one line of setup:
`update(name, sell_in, quality)` builds an `Item`, runs `GildedRose([item]).update_quality()` once, returns the item.

**Step 1.2 — One behaviour per test, one commit per test** (`test: pin <behaviour>`). Use `@pytest.mark.parametrize` where only the numbers change. The branches to pin, read straight from the legacy code (input `sell_in, quality` → expected `sell_in, quality`):

| Item | Case | Input | Expected |
|---|---|---|---|
| Normal (`"foo"`) | before sell date | 5, 10 | 4, 9 |
| | quality already 0 | 5, 0 | 4, 0 |
| | on the sell date (drops twice) | 0, 10 | -1, 8 |
| | after the sell date | -1, 10 | -2, 8 |
| | after sell date, quality 1 (never negative) | 0, 1 | -1, 0 |
| Aged Brie | before sell date | 5, 10 | 4, 11 |
| | at 50 | 5, 50 | 4, 50 |
| | after sell date (rises twice) | 0, 10 | -1, 12 |
| | after sell date at 49 | 0, 49 | -1, 50 |
| Sulfuras | never changes | 5, 80 | 5, 80 |
| | after sell date | -1, 80 | -1, 80 |
| Backstage passes | more than 10 days | 11, 20 | 10, 21 |
| | 10 days | 10, 20 | 9, 22 |
| | 6 days | 6, 20 | 5, 22 |
| | 5 days | 5, 20 | 4, 23 |
| | 1 day | 1, 20 | 0, 23 |
| | concert over | 0, 20 | -1, 0 |
| | capped at 50 | 5, 49 | 4, 50 |
| | capped at 50 (10 days) | 10, 49 | 9, 50 |

The boundaries (11/10, 6/5, 1/0, 49/50, quality 1/0) are where the bugs hide, so each gets its own case.

**Step 1.3 — Prove the net works.**
- `pytest --cov --cov-report=term-missing` → every branch of `update_quality()` must be covered (no partial branches). Add tests for any missed branch. `Item.__repr__` is not update logic, so it may stay uncovered.
- Break the code on purpose (e.g. change `< 11` to `< 10`, or `quality - 1` to `quality - 2`), confirm a test fails, then `git checkout gilded_rose.py`. Do this for 3 or 4 spots. Note which test caught each one (good material for the CoE reflection).

---

## Phase 2 — Refactor in small steps (`gilded_rose.py`)

One refactoring per commit, message names the smell and the refactoring, e.g.
`refactor: Replace Nested Conditional with Guard Clauses for Sulfuras (Deep Nesting)`. Tests green before every commit.

| # | Smell | Refactoring (Fowler catalogue name) | What changes |
|---|---|---|---|
| 1 | Magic strings repeated | Replace Magic Literal | `AGED_BRIE`, `BACKSTAGE`, `SULFURAS` constants |
| 2 | Duplicated conditional (`quality < 50`, `quality > 0`) | Extract Function | `_increase_quality(item)` / `_decrease_quality(item)` that enforce 0 and 50 |
| 3 | Deep nesting, Sulfuras special-cased in 3 places | Replace Nested Conditional with Guard Clauses | `if item.name == SULFURAS: continue` at the top of the loop |
| 4 | One long method handles every item type with negated checks | Extract Function + Decompose Conditional | `_update_brie`, `_update_backstage`, `_update_normal`, each doing its own sell_in and quality; the loop picks one with positive checks (`if item.name == AGED_BRIE: ... elif ...`) |

Step 4 is the biggest, so take it one item type per commit (Brie, then Backstage, then normal items), running the tests after each one.

Stop at plain functions dispatched by name. Turning item types into small classes (Replace Conditional with Polymorphism) is Day 5's exercise ("refactor once more toward small objects"), so leave it for then.

If a step goes red and the fix isn't obvious in a minute: `git checkout gilded_rose.py` and take a smaller step.

---

## Phase 3 — Conjured items, test-first

Requirement: "Conjured items degrade in Quality twice as fast as normal items."

Decide first: an item is Conjured if its name starts with `"Conjured"` (the sample is `"Conjured Mana Cake"`). Note this decision in the README.

Red-green cycles, `test:` then `feat:` commits:
1. before sell date: `Conjured Mana Cake`, 5, 10 → 4, 8
2. after sell date: 0, 10 → -1, 6
3. never negative: 5, 1 → 4, 0 and 0, 3 → -1, 0

Then refactor if the new function duplicates `_update_normal` (e.g. a shared degrade step with a rate).

---

## Phase 4 — Write-up and PR

- `code/part-2/day-04-gilded-rose/README.md`: add "Tests" (what's pinned, coverage result from a real run), "Refactoring log" (the Phase 2 table with commit hashes), "Conjured" (the decision).
- `part-2/day-04-refactoring-legacy-code.md`: links to code and README, plus your own key learnings, reflection ("how I knew each step was safe") and AI use section.
- Root `README.md`: add the Day 4 row under Part 2.
- Housekeeping: in `CLAUDE.md`, change "Day 4 (`day-04-*`) is SQL/Postgres exercises" to say Part 1, so it doesn't describe the Part 2 Day 4.
- Push the branch and open one PR for the day.

---

## Verification

- `pytest -v` green at every commit (`git rebase -x "cd code/part-2/day-04-gilded-rose && venv/bin/pytest -q" <base>` can re-check the whole history at the end).
- `pytest --cov --cov-report=term-missing`: every branch of the update logic covered before Phase 2 starts and after it ends.
- `git log --oneline` reads as the story: tests, then named refactorings, then Conjured test/feat pairs.
