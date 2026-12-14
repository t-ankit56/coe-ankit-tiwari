# Design notes

- **Thin base class, not a template.** `InventoryItem` holds the item and the quality helpers (0 to 50); each class writes its own full `update()`. A template `update()` with hooks was rejected: Backstage (two thresholds, drops to 0) and Sulfuras (does nothing) don't share the shape, so some classes would override hooks only to switch them off. The cost is a little repetition, such as `self.item.sell_in -= 1` in four classes.
- **Base class decided before step 1.** Building it first meant each class was written once and never edited again.
- **`NormalItem` and `ConjuredItem` stay separate.** They differ only in how much quality drops. Two cases may be a coincidence; merge them if a third item with the same shape appears.
- **Conjured is the one conditional left in `update_quality`.** It matches by name prefix (Day 4's decision), which a dict lookup by exact name cannot do.
- **The class lookup stays inside `update_quality`.** A separate factory function was tried in step 6 and inlined in step 7: it added a name to follow without adding behaviour.
- **Unknown names are normal items.** `ITEM_CLASSES.get(item.name, NormalItem)`, the same default as the Day 4 `else:` branch.
