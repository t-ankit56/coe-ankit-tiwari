# Day 5 — Gilded Rose toward small objects, step by step

## Context

Part 2, Day 5 of the RevSpring K1 planner: "Object-Oriented Design & Dependencies in Python". The starting point is a copy of the finished Day 4 project (`code/part-2/day-04-gilded-rose`, as merged in PR #12), so Day 4 stays untouched. The 23 Day 4 tests pass on the copy, with every branch covered.

The planner's criteria, which this guide maps onto:
1. Explains single responsibility and dependency inversion in Python
2. Gives a clear OCP example from own work
3. Refactors conditionals into small objects with tests green
4. Explains when duplication is better than a wrong abstraction

The planner's exercises: compare Day 4 with Sandi Metz's approach in *All the Little Things* and refactor once more toward small objects; write a short note on one OCP example from your own past work.

Ground rules for the whole day:
- Never change the `Item` class (kata rule). The small objects hold an `Item`; they do not replace it.
- The existing tests are the safety net and do not change during Phase 2. They test through `GildedRose(...).update_quality()` only, so they don't care how the inside is shaped.
- Run `pytest` after every edit. Commit after every green run, one refactoring per commit, naming it (`refactor: <Refactoring> for <what> (<smell>)`).
- If a step goes red and the fix isn't obvious in a minute: `git checkout gilded_rose.py` and take a smaller step.

Work from `code/part-2/day-05-gilded-rose-small-objects` with `source venv/bin/activate`.

---

## Phase 1 — Compare Day 4 with Sandi Metz

Before touching code, note (in the README, "Day 4 vs Sandi Metz") where the two differ:

| | Day 4 | Sandi Metz |
|---|---|---|
| Unit of behaviour | one function per item type | one class per item type |
| Choosing the behaviour | `if / elif` on the name inside `update_quality` | a lookup (name → class), with a default |
| Sulfuras | a guard clause (`continue`) | a class whose update does nothing |
| Adding Conjured | add a function **and** edit the `if / elif` | add a class and one lookup entry |
| Shared code | `_increase_quality` / `_decrease_quality` helpers | she accepts some duplication first and extracts only what is truly shared |

The smell left in Day 4: `update_quality` still has a conditional on `item.name` that must be edited for every new item type. That is the OCP violation Phase 2 removes.

---

## Phase 2 — Replace Conditional with Polymorphism (`gilded_rose.py`)

Each step moves one branch of the `if / elif` into a small class. Every class takes the `Item` in its constructor and has one method, `update()`, that changes that item's `sell_in` and `quality` itself (Tell Don't Ask: `update_quality` tells the object to update; it no longer reads the name to decide what to do).

**Decision first — duplication or abstraction?** It is made before step 1, so every class is written once on the right base and never revisited.

- (a) Rejected: a base class with an `update()` template that each class fills in. The item rules don't share one shape (Backstage has two thresholds and drops to 0, Sulfuras does nothing), so the template would need hooks that some classes override only to switch them off. That is the wrong abstraction.
- (b) Chosen: a thin base class `InventoryItem` that holds the item and the quality-limit helpers (`_increase_quality`, `_decrease_quality` as methods, enforcing 0 and 50). Each class writes its own full `update()`, accepting small repetition such as `self.item.sell_in -= 1`.
- `NormalItem` and `ConjuredItem` differ only in how much quality drops. They stay separate for now: two cases are a coincidence, three would be a pattern.

Note the choice and the reason in `NOTES.md` in your own words. It is material for the reflection ("when is duplication cheaper than the wrong abstraction").

| # | Smell | Refactoring | What changes |
|---|---|---|---|
| 1 | Function per type, no object owns the behaviour | Extract Class + Replace Function with Command | `class InventoryItem` (item + quality helpers as methods) and `class NormalItem(InventoryItem)` with `update()`; the `else:` branch calls `NormalItem(item).update()`; `_update_normal_item` is removed |
| 2 | same | Replace Function with Command | `class AgedBrie(InventoryItem)`; `_update_aged_brie` is removed |
| 3 | same | Replace Function with Command | `class BackstagePass(InventoryItem)`; `_update_backstage_passes` is removed |
| 4 | same | Replace Function with Command | `class ConjuredItem(InventoryItem)`; `_update_conjured_item` is removed |
| 5 | Special case handled by a guard clause | Introduce Special Case | `class Sulfuras(InventoryItem)` whose `update()` does nothing; the `continue` goes away |
| 6 | Conditional picks the class by name (Switch Statements) | Replace Conditional with Polymorphism | a module-level `ITEM_CLASSES = {AGED_BRIE: AgedBrie, ...}` dict and a small factory function that picks the class; `update_quality` calls it and tells the object to `update()`; the module-level `_increase_quality` / `_decrease_quality` are deleted once nothing calls them |
| 7 | Needless indirection | Inline Function | the factory's lookup moves into `update_quality`, and the factory is removed |

Notes:
- Conjured matches by prefix (`name.startswith("Conjured")`, Day 4's decision), so a plain dict lookup cannot find it. The lookup checks the prefix first, then falls back to `ITEM_CLASSES.get(item.name, NormalItem)`. Write down that this is the one conditional left and why.
- After step 7, adding a new item type means adding a class and one dict entry. `update_quality` does not change: that is the OCP result to show in the README.

---

## Phase 3 — Write-up and PR

- `README.md` (project): Starting point (copied from Day 4), Setup/Run, "Day 4 vs Sandi Metz" (Phase 1 table), "Refactoring log" (Phase 2 table with commit hashes), "Adding an item type" (the OCP result), coverage from a real run.
- `NOTES.md`: one line per design decision (the thin base class over a template, the Conjured prefix check, the class lookup inside `update_quality`).
- `part-2/day-05-object-oriented-design.md`: links to code and README; key learnings (single responsibility, dependency inversion, OCP, Tell Don't Ask), the OCP note from your own past work, reflection and AI use are in your own words.
- Root `README.md`: add the Day 5 row under Part 2.
- Push the branch and open one PR for the day.

---

## Verification

- `pytest -q` green at every commit (`git rebase -x "cd code/part-2/day-05-gilded-rose-small-objects && venv/bin/pytest -q" main` re-checks the whole history at the end).
- `pytest --cov --cov-report=term-missing`: no partial branches before Phase 2 starts and after it ends.
- `python texttest_fixture.py 30` gives the same output before and after (save it to a file at the start and `diff` at the end).
- `git log --oneline` reads as the story: the copy, then the named refactorings one class at a time.
