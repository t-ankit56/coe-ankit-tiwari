from gilded_rose import GildedRose, Item


def update(name, sell_in, quality):
    item = Item(name, sell_in, quality)
    GildedRose([item]).update_quality()
    return item


def test_normal_item_loses_one_quality_and_one_sell_in_day_before_sell_date():
    item = update("foo", sell_in=5, quality=10)

    assert (item.sell_in, item.quality) == (4, 9)


def test_normal_item_quality_never_drops_below_zero():
    item = update("foo", sell_in=5, quality=0)

    assert (item.sell_in, item.quality) == (4, 0)


def test_normal_item_loses_two_quality_on_sell_date():
    item = update("foo", sell_in=0, quality=10)

    assert (item.sell_in, item.quality) == (-1, 8)


def test_normal_item_loses_two_quality_after_sell_date():
    item = update("foo", sell_in=-1, quality=10)

    assert (item.sell_in, item.quality) == (-2, 8)


def test_normal_item_quality_stops_at_zero_when_dropping_twice():
    item = update("foo", sell_in=0, quality=1)

    assert (item.sell_in, item.quality) == (-1, 0)


def test_aged_brie_gains_one_quality_before_sell_date():
    item = update("Aged Brie", sell_in=5, quality=10)

    assert (item.sell_in, item.quality) == (4, 11)


def test_aged_brie_quality_never_rises_above_fifty():
    item = update("Aged Brie", sell_in=5, quality=50)

    assert (item.sell_in, item.quality) == (4, 50)


def test_aged_brie_gains_two_quality_after_sell_date():
    item = update("Aged Brie", sell_in=0, quality=10)

    assert (item.sell_in, item.quality) == (-1, 12)


def test_aged_brie_quality_stops_at_fifty_when_gaining_twice():
    item = update("Aged Brie", sell_in=0, quality=49)

    assert (item.sell_in, item.quality) == (-1, 50)


def test_sulfuras_never_changes():
    item = update("Sulfuras, Hand of Ragnaros", sell_in=5, quality=80)

    assert (item.sell_in, item.quality) == (5, 80)


def test_sulfuras_never_changes_after_sell_date():
    item = update("Sulfuras, Hand of Ragnaros", sell_in=-1, quality=80)

    assert (item.sell_in, item.quality) == (-1, 80)


def test_backstage_passes_gain_one_quality_more_than_ten_days_out():
    item = update("Backstage passes to a TAFKAL80ETC concert", sell_in=11, quality=20)

    assert (item.sell_in, item.quality) == (10, 21)


def test_backstage_passes_gain_two_quality_ten_days_out():
    item = update("Backstage passes to a TAFKAL80ETC concert", sell_in=10, quality=20)

    assert (item.sell_in, item.quality) == (9, 22)


def test_backstage_passes_gain_two_quality_six_days_out():
    item = update("Backstage passes to a TAFKAL80ETC concert", sell_in=6, quality=20)

    assert (item.sell_in, item.quality) == (5, 22)


def test_backstage_passes_gain_three_quality_five_days_out():
    item = update("Backstage passes to a TAFKAL80ETC concert", sell_in=5, quality=20)

    assert (item.sell_in, item.quality) == (4, 23)


def test_backstage_passes_gain_three_quality_one_day_out():
    item = update("Backstage passes to a TAFKAL80ETC concert", sell_in=1, quality=20)

    assert (item.sell_in, item.quality) == (0, 23)


def test_backstage_passes_quality_drops_to_zero_after_concert():
    item = update("Backstage passes to a TAFKAL80ETC concert", sell_in=0, quality=20)

    assert (item.sell_in, item.quality) == (-1, 0)


def test_backstage_passes_quality_capped_at_fifty_five_days_out():
    item = update("Backstage passes to a TAFKAL80ETC concert", sell_in=5, quality=49)

    assert (item.sell_in, item.quality) == (4, 50)


def test_backstage_passes_quality_capped_at_fifty_ten_days_out():
    item = update("Backstage passes to a TAFKAL80ETC concert", sell_in=10, quality=49)

    assert (item.sell_in, item.quality) == (9, 50)


def test_conjured_item_loses_two_quality_before_sell_date():
    item = update("Conjured Mana Cake", sell_in=5, quality=10)

    assert (item.sell_in, item.quality) == (4, 8)


def test_conjured_item_loses_four_quality_after_sell_date():
    item = update("Conjured Mana Cake", sell_in=0, quality=10)

    assert (item.sell_in, item.quality) == (-1, 6)


def test_conjured_item_quality_never_drops_below_zero():
    item = update("Conjured Mana Cake", sell_in=5, quality=1)

    assert (item.sell_in, item.quality) == (4, 0)


def test_conjured_item_quality_never_drops_below_zero_after_sell_date():
    item = update("Conjured Mana Cake", sell_in=0, quality=3)

    assert (item.sell_in, item.quality) == (-1, 0)
