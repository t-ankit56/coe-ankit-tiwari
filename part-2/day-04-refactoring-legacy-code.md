# Part 2 · Day 4 — Refactoring Legacy Code Safely

**Date completed:** 2026-12-14 · **Time spent:** _(fill in)_

## Success criteria

| Criterion (copied from the planner) | Done? | Evidence (link or section below) |
| --- | --- | --- |
| Explains what refactoring is and is not | _(fill in)_ | [Key learnings](#key-learnings) |
| Writes characterisation tests before changing code | Yes | [Exercise 1](#exercise-1-characterisation-tests) · [README](../code/part-2/day-04-gilded-rose/README.md#tests) |
| Refactors in small steps with tests green throughout | Yes | [Exercise 2](#exercise-2-refactor-in-small-steps) · [README](../code/part-2/day-04-gilded-rose/README.md#refactoring-log) |
| Names the smell and refactoring for each step | Yes | [Exercise 2](#exercise-2-refactor-in-small-steps) |
| Adds a feature test-first to cleaned code | Yes | [Exercise 3](#exercise-3-conjured-items-test-first) · [README](../code/part-2/day-04-gilded-rose/README.md#conjured-items) |

## Key learnings

### Refactoring: what it is and is not

_(your own words)_

### Characterisation tests

_(your own words)_

### Code smells

_(your own words)_

### Named refactorings

_(your own words)_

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

_How I knew each step was safe (for the CoE call): your own words._

## AI use

_(your own words)_

## Open questions

- _(add any)_

## Changes after review

- None yet.
