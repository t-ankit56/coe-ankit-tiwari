# Part 2 · Day 5 — Object-Oriented Design & Dependencies in Python

**Date completed:** 2026-12-14 · **Time spent:** ~ <!-- your time --> hours

## Success criteria

| Criterion (copied from the planner) | Done? | Evidence (link or section below) |
| --- | --- | --- |
| Explains single responsibility and dependency inversion in Python | | [Key learnings](#key-learnings) |
| Gives a clear OCP example from own work | | [Exercise 2](#exercise-2-ocp-example-from-my-own-work) |
| Refactors conditionals into small objects with tests green | Yes | [Exercise 1](#exercise-1-refactor-toward-small-objects) · [README](../code/part-2/day-05-gilded-rose-small-objects/README.md#refactoring-log) |
| Explains when duplication is better than a wrong abstraction | | [Reflection](#reflection) |

## Key learnings

### Single responsibility

<!-- your own words -->

### Dependency inversion

<!-- your own words -->

### Open-Closed Principle

<!-- your own words -->

### Tell Don't Ask

<!-- your own words -->

## Exercises

Code, setup and decisions: [README](../code/part-2/day-05-gilded-rose-small-objects/README.md) · [NOTES.md](../code/part-2/day-05-gilded-rose-small-objects/NOTES.md). Plan followed: [small-objects-plan.md](../code/part-2/day-05-gilded-rose-small-objects/small-objects-plan.md).

### Exercise 1: Refactor toward small objects

Compared with Sandi Metz's approach ([table](../code/part-2/day-05-gilded-rose-small-objects/README.md#day-4-vs-sandi-metz)), the Day 4 code still chose each item's behaviour with an `if / elif` on the name. Six `refactor:` commits moved each item type into its own small class and replaced the `if / elif` with a name-to-class lookup. The 23 tests did not change and stayed green at every step, and the 30-day fixture output matched the saved baseline after each one.

```
$ git log --oneline --grep "^refactor:" -- code/part-2/day-05-gilded-rose-small-objects
ef66695 refactor: Replace Conditional with Polymorphism for item types (Switch Statements)
3b8f4e3 refactor: Introduce Special Case Sulfuras (guard clause for a special case)
fb46687 refactor: Replace Function with Command for ConjuredItem (no object owns the behaviour)
0d3d6ee refactor: Replace Function with Command for BackstagePass (no object owns the behaviour)
10d29ed refactor: Replace Function with Command for AgedBrie (no object owns the behaviour)
035e3a5 refactor: Extract Class InventoryItem and Replace Function with Command for NormalItem (no object owns the behaviour)
```

A new item type now needs a new class and one dict entry, with no change to `GildedRose` ([README](../code/part-2/day-05-gilded-rose-small-objects/README.md#adding-an-item-type)).

### Exercise 2: OCP example from my own work

<!-- your own words -->

## Reflection

When is duplication cheaper than the wrong abstraction?

<!-- your own words -->

## AI use

<!-- your own words -->

## Changes after review

- None yet.
