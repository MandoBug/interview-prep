import random
from collections import OrderedDict

import pytest

from lru_cache import LRUCache


# ---------- Level 1 ----------

@pytest.mark.parametrize("bad", [0, -3])
def test_bad_capacity_raises(bad):
    with pytest.raises(ValueError):
        LRUCache(bad)


def test_put_then_get():
    c = LRUCache(2)
    c.put("a", 1)
    assert c.get("a") == 1
    assert len(c) == 1


def test_missing_key_returns_default():
    c = LRUCache(2)
    assert c.get("nope") is None
    assert c.get("nope", -1) == -1


def test_evicts_least_recently_used():
    c = LRUCache(2)
    c.put("a", 1)
    c.put("b", 2)
    c.put("c", 3)  # a is oldest, so a goes
    assert "a" not in c
    assert c.get("b") == 2
    assert c.get("c") == 3
    assert len(c) == 2


def test_get_refreshes_recency():
    c = LRUCache(2)
    c.put("a", 1)
    c.put("b", 2)
    c.get("a")      # now b is the oldest
    c.put("c", 3)   # so b goes, not a
    assert "b" not in c
    assert c.keys() == ["a", "c"]


def test_put_existing_updates_and_refreshes():
    c = LRUCache(2)
    c.put("a", 1)
    c.put("b", 2)
    c.put("a", 10)  # update, no eviction, a is now newest
    assert len(c) == 2
    assert c.get("a") == 10
    c.put("c", 3)   # b is oldest now
    assert c.keys() == ["a", "c"]


def test_contains_does_not_refresh():
    c = LRUCache(2)
    c.put("a", 1)
    c.put("b", 2)
    assert "a" in c   # just a peek
    c.put("c", 3)     # a is still oldest, so a goes
    assert "a" not in c


def test_capacity_one():
    c = LRUCache(1)
    c.put("a", 1)
    c.put("b", 2)
    assert c.keys() == ["b"]
    assert c.get("a") is None


def test_none_is_a_valid_value():
    c = LRUCache(2)
    c.put("a", None)
    assert "a" in c
    assert c.get("a", "missing") is None


def test_keys_order_least_to_most_recent():
    c = LRUCache(3)
    for k in "abc":
        c.put(k, k)
    c.get("a")
    assert c.keys() == ["b", "c", "a"]


def test_random_ops_match_reference():
    # Compares your cache against a simple trusted version for 2000 random ops.
    rng = random.Random(7)
    cap = 4
    mine = LRUCache(cap)
    ref = OrderedDict()
    for _ in range(2000):
        k = rng.randint(0, 9)
        if rng.random() < 0.5:
            v = rng.randint(0, 100)
            mine.put(k, v)
            ref[k] = v
            ref.move_to_end(k)
            if len(ref) > cap:
                ref.popitem(last=False)
        else:
            expected = ref.get(k)
            if k in ref:
                ref.move_to_end(k)
            assert mine.get(k) == expected
        assert mine.keys() == list(ref.keys())


# ---------- Level 2 ----------

def test_delete():
    c = LRUCache(3)
    c.put("a", 1)
    c.put("b", 2)
    c.put("c", 3)
    assert c.delete("b") is True
    assert c.delete("b") is False
    assert c.keys() == ["a", "c"]
    assert len(c) == 2


def test_delete_then_reuse_space():
    c = LRUCache(2)
    c.put("a", 1)
    c.put("b", 2)
    c.delete("a")
    c.put("c", 3)  # room was freed, nothing should be evicted
    assert c.keys() == ["b", "c"]


def test_delete_only_item_then_put():
    c = LRUCache(2)
    c.put("a", 1)
    c.delete("a")
    assert c.keys() == []
    c.put("b", 2)
    assert c.keys() == ["b"]


def test_stats():
    c = LRUCache(1)
    c.get("x")          # miss
    c.put("a", 1)
    c.get("a")          # hit
    c.put("b", 2)       # eviction
    c.get("a")          # miss
    assert c.stats() == {"hits": 1, "misses": 2, "evictions": 1}


def test_on_evict_called_with_key_and_value():
    evicted = []
    c = LRUCache(2, on_evict=lambda k, v: evicted.append((k, v)))
    c.put("a", 1)
    c.put("b", 2)
    c.put("c", 3)
    c.delete("b")       # delete is not an eviction
    assert evicted == [("a", 1)]
