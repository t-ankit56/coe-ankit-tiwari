# Part 2 · Day 5 — Object-Oriented Design & Dependencies in Python

**Date completed:** 2026-12-14 · **Time spent:** ~ 4 hours

## Success criteria

| Criterion (copied from the planner) | Done? | Evidence (link or section below) |
| --- | --- | --- |
| Explains single responsibility and dependency inversion in Python | Yes | [Key learnings](#key-learnings) |
| Gives a clear OCP example from own work | Yes | [Exercise 2](#exercise-2-ocp-example-from-my-own-work) |
| Refactors conditionals into small objects with tests green | Yes | [Exercise 1](#exercise-1-refactor-toward-small-objects) · [README](../code/part-2/day-05-gilded-rose-small-objects/README.md#refactoring-log) |
| Explains when duplication is better than a wrong abstraction | Yes | [Reflection](#reflection) |

## Key learnings

### Single responsibility

A class should have one reason to change. In the Day 4 code, `update_quality` changed whenever any item's rule changed. Now each rule lives in its own class: if the Backstage rule changes, only `BackstagePass` changes. `GildedRose` has one job left, updating every item each day, and `InventoryItem` has one job, keeping quality between 0 and 50.

### Dependency inversion

High-level code should not depend on low-level details; both should depend on an abstraction.

In Python the abstraction is usually just "an object with this method", and the detail is passed in instead of created inside:

```python
class OrderService:
    def __init__(self, notifier):      # any object with send()
        self.notifier = notifier

    def place(self, order):
        self.notifier.send(f"Order {order} placed")


OrderService(EmailNotifier()).place(42)   # real email in the app
OrderService(FakeNotifier()).place(42)    # fake in tests, no email sent
```

`OrderService` never imports `EmailNotifier`. It only knows it gets something with `send()`, so the notifier can change without touching `OrderService`.

### Open-Closed Principle

Code should be open for extension but closed for modification: new behaviour comes from adding code, not from editing code that already works. After the refactor, a new Gilded Rose item type is a new class and one entry in `ITEM_CLASSES`; `update_quality` is not touched. On Day 4, the same change meant editing the `if / elif`.

### Tell Don't Ask

Put the behaviour next to the data it uses. The Day 4 loop asked each item for its name and then decided what to do with its `sell_in` and `quality`. Now `update_quality` just tells each object to `update()`, and the object, which holds the item, changes its own data.

## Exercises

Code, setup and decisions: [README](../code/part-2/day-05-gilded-rose-small-objects/README.md) · [NOTES.md](../code/part-2/day-05-gilded-rose-small-objects/NOTES.md). Plan followed: [small-objects-plan.md](../code/part-2/day-05-gilded-rose-small-objects/small-objects-plan.md).

### Exercise 1: Refactor toward small objects

Compared with Sandi Metz's approach ([table](../code/part-2/day-05-gilded-rose-small-objects/README.md#day-4-vs-sandi-metz)), the Day 4 code still chose each item's behaviour with an `if / elif` on the name. Seven `refactor:` commits moved each item type into its own small class and replaced the `if / elif` with a name-to-class lookup. The 23 tests did not change and stayed green at every step, and the 30-day fixture output matched the saved baseline after each one.

```
$ git log --oneline --grep "^refactor:" -- code/part-2/day-05-gilded-rose-small-objects
d39d26d refactor: Inline Function for the item class lookup (needless indirection)
ef66695 refactor: Replace Conditional with Polymorphism for item types (Switch Statements)
3b8f4e3 refactor: Introduce Special Case Sulfuras (guard clause for a special case)
fb46687 refactor: Replace Function with Command for ConjuredItem (no object owns the behaviour)
0d3d6ee refactor: Replace Function with Command for BackstagePass (no object owns the behaviour)
10d29ed refactor: Replace Function with Command for AgedBrie (no object owns the behaviour)
035e3a5 refactor: Extract Class InventoryItem and Replace Function with Command for NormalItem (no object owns the behaviour)
```

A new item type now needs a new class and one dict entry, with no change to `update_quality` ([README](../code/part-2/day-05-gilded-rose-small-objects/README.md#adding-an-item-type)).

### Exercise 2: OCP example from my own work

I had to develop a class which used to do different calculations based on user input. So for that class every calculation was a method. And when new calculations were required a new method was added rather than changing the older methods which clearly demonstrates the Open-Closed Principle.

## Reflection

When is duplication cheaper than the wrong abstraction?

Duplication is cheaper when the shared shape is not clear yet. Repeated code is easy to see and easy to fix later, but a wrong abstraction spreads every change across the base class and its subclasses, and people keep bending it to fit new cases instead of removing it.

I had this choice today. A base class with a template `update()` would have removed the repeated `self.item.sell_in -= 1`, but Backstage (two thresholds, drops to 0) and Sulfuras (does nothing) don't fit one shape, so some classes would have overridden hooks only to switch them off. I kept a thin base class with only what is truly shared, the 0 to 50 quality limits, and let each class write its own `update()`.

## AI use

- **Claude Code:** copied the Day 4 project as the starting point, and wrote the step-by-step plan ([small-objects-plan.md](../code/part-2/day-05-gilded-rose-small-objects/small-objects-plan.md)) with me. I chose the thin base class after it explained the options, and asked for the base class to be built in step 1 so no class had to be edited twice.
- **Claude Code:** wrote the seven refactoring steps one at a time. I approved each step before it was made, and every step was committed separately with the tests and fixture output checked.
- **Claude Code:** drafted the README, NOTES.md and this write-up, which I reviewed and edited.

## Changes after review

- None yet.
