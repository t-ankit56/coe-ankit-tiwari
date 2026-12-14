# -*- coding: utf-8 -*-

AGED_BRIE = "Aged Brie"
BACKSTAGE_PASSES = "Backstage passes to a TAFKAL80ETC concert"
SULFURAS = "Sulfuras, Hand of Ragnaros"


class GildedRose(object):

    def __init__(self, items):
        self.items = items

    def update_quality(self):
        for item in self.items:
            if item.name == SULFURAS:
                continue
            if item.name == AGED_BRIE:
                _update_aged_brie(item)
                continue
            if item.name != BACKSTAGE_PASSES:
                _decrease_quality(item)
            else:
                _increase_quality(item)
                if item.sell_in < 11:
                    _increase_quality(item)
                if item.sell_in < 6:
                    _increase_quality(item)
            item.sell_in = item.sell_in - 1
            if item.sell_in < 0:
                if item.name != BACKSTAGE_PASSES:
                    _decrease_quality(item)
                else:
                    item.quality = item.quality - item.quality


def _update_aged_brie(item):
    _increase_quality(item)
    item.sell_in = item.sell_in - 1
    if item.sell_in < 0:
        _increase_quality(item)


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
