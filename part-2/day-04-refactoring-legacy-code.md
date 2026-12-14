# Part 2 · Day 4 — Refactoring Legacy Code Safely

**Date completed:** 2026-12-14 · **Time spent:** ~ 4 hours

## Success criteria

| Criterion (copied from the planner) | Done? | Evidence (link or section below) |
| --- | --- | --- |
| Explains what refactoring is and is not | Yes | [Key learnings](#key-learnings) |
| Writes characterisation tests before changing code | Yes | [Exercise 1](#exercise-1-characterisation-tests) · [README](../code/part-2/day-04-gilded-rose/README.md#tests) |
| Refactors in small steps with tests green throughout | Yes | [Exercise 2](#exercise-2-refactor-in-small-steps) · [README](../code/part-2/day-04-gilded-rose/README.md#refactoring-log) |
| Names the smell and refactoring for each step | Yes | [Exercise 2](#exercise-2-refactor-in-small-steps) |
| Adds a feature test-first to cleaned code | Yes | [Exercise 3](#exercise-3-conjured-items-test-first) · [README](../code/part-2/day-04-gilded-rose/README.md#conjured-items) |

## Key learnings

### Refactoring: what it is and is not


Refactoring means changing the structure of the code without changing what it does. It is meant to write clean code with better design which is readable. The tests must stay green after every step, and if one goes red the step was not a refactoring. It is not adding a feature, fixing a bug or rewriting the code in one go.

### Characterisation tests

In characterisation tests we record what the code does today before refactoring it. These tests are important because while refactoring we do not want any behavior to change.

### Code smells

The smells I found in the legacy code:

- **Magic strings:** the full item names were typed out in eight places.
- **Duplicated conditional:** the `quality < 50` and `quality > 0` checks were repeated before every change to quality.
- **Deep nesting:** up to six levels of `if`, with Sulfuras special-cased in three places.
- **Long method:** one loop handled every item type through negated checks like `!= "Aged Brie" and != "Backstage passes..."`.


## Exercises

Code, setup and decisions: [README](../code/part-2/day-04-gilded-rose/README.md). Plan followed: [gilded-rose-plan.md](../code/part-2/day-04-gilded-rose/gilded-rose-plan.md).

### Exercise 1: Characterisation tests

19 tests pin what the legacy `update_quality()` does, written before `gilded_rose.py` was touched, one commit each. Every branch of the update logic is covered (`BrPart 0`); the only line not run is `Item.__repr__`. Breaking the code on purpose in four places failed at least one test each time ([table](../code/part-2/day-04-gilded-rose/README.md#checking-the-tests-can-fail)).

| Item | Tests | Boundaries pinned |
| --- | --- | --- |
| Normal | 5 | quality 0, sell date 0 and after, quality 1 dropping twice |
| Aged Brie | 4 | quality 50, after sell date, 49 gaining twice |
| Sulfuras | 2 | before and after sell date |
| Backstage passes | 8 | 11/10, 6/5, 1/0 days, quality 49 at 5 and 10 days |

### Exercise 2: Refactor in small steps

Six `refactor:` commits, each green, each naming the smell and the refactoring:

```
$ git log --oneline --grep "^refactor:" -- code/part-2/day-04-gilded-rose
27f1047 refactor: Extract Function _update_normal_item and Decompose Conditional (Long Method)
db575ae refactor: Extract Function _update_backstage_passes (Long Method)
69573c4 refactor: Extract Function _update_aged_brie (Long Method)
3e8d2e1 refactor: Replace Nested Conditional with Guard Clauses for Sulfuras (Deep Nesting)
85ccff7 refactor: Extract Function for quality limits (Duplicated Conditional)
29117d8 refactor: Replace Magic Literal for item names (Magic Strings)
```

### Exercise 3: Conjured items test-first

Two red-green cycles (`test:` failing, then `feat:`), then two tests that pin the quality floor and passed on the first run. Decision: an item is Conjured if its name starts with `"Conjured"`.

```
$ pytest -q
.......................                                                  [100%]
23 passed in 0.01s
```

## Reflection

Characterisation tests should always precede refactoring. 
I checked that the tests are actually catching mistakes by changing the code temporarily.
Every step was small and manageable so that a hidden bug might not pass through.
This was a good exercise making me understand the correct method of refactoring and dealing with legacy code, and how to identify what to refactor.


## AI use

- **Claude Code:** set up the project (venv, pytest config and the legacy code from Emily Bache's repo), and wrote the step-by-step plan ([gilded-rose-plan.md](../code/part-2/day-04-gilded-rose/gilded-rose-plan.md)) with me.
- **Claude Code:** wrote the tests, the refactoring and the Conjured feature one step at a time. I approved each step before it was made, and every step was committed separately.

## Changes after review

- None yet.
