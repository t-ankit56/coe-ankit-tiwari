# -*- coding: utf-8 -*-

AGED_BRIE = "Aged Brie"
BACKSTAGE_PASSES = "Backstage passes to a TAFKAL80ETC concert"
SULFURAS = "Sulfuras, Hand of Ragnaros"
CONJURED = "Conjured"


class GildedRose(object):

    def __init__(self, items):
        self.items = items

    def update_quality(self):
        for item in self.items:
            if item.name == SULFURAS:
                Sulfuras(item).update()
            elif item.name == AGED_BRIE:
                AgedBrie(item).update()
            elif item.name == BACKSTAGE_PASSES:
                BackstagePass(item).update()
            elif item.name.startswith(CONJURED):
                ConjuredItem(item).update()
            else:
                NormalItem(item).update()


class InventoryItem:

    def __init__(self, item):
        self.item = item

    def _increase_quality(self):
        if self.item.quality < 50:
            self.item.quality = self.item.quality + 1

    def _decrease_quality(self):
        if self.item.quality > 0:
            self.item.quality = self.item.quality - 1


class NormalItem(InventoryItem):

    def update(self):
        self._decrease_quality()
        self.item.sell_in = self.item.sell_in - 1
        if self.item.sell_in < 0:
            self._decrease_quality()


class AgedBrie(InventoryItem):

    def update(self):
        self._increase_quality()
        self.item.sell_in = self.item.sell_in - 1
        if self.item.sell_in < 0:
            self._increase_quality()


class BackstagePass(InventoryItem):

    def update(self):
        self._increase_quality()
        if self.item.sell_in < 11:
            self._increase_quality()
        if self.item.sell_in < 6:
            self._increase_quality()
        self.item.sell_in = self.item.sell_in - 1
        if self.item.sell_in < 0:
            self.item.quality = self.item.quality - self.item.quality


class ConjuredItem(InventoryItem):

    def update(self):
        self._decrease_quality()
        self._decrease_quality()
        self.item.sell_in = self.item.sell_in - 1
        if self.item.sell_in < 0:
            self._decrease_quality()
            self._decrease_quality()


class Sulfuras(InventoryItem):

    def update(self):
        pass


def _increase_quality(item):
    if item.quality < 50:
        item.quality = item.quality + 1


def _decrease_quality(item):
    if item.quality > 0:
        item.quality = item.quality - 1


class Item:
    def __init__(self, name, sell_in, quality):
        self.name = name
        self.sell_in = sell_in
        self.quality = quality

    def __repr__(self):
        return "%s, %s, %s" % (self.name, self.sell_in, self.quality)
