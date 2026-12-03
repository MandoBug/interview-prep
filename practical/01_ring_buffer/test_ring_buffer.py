import pytest

from ring_buffer import BufferFullError, RingBuffer


# ---------- Level 1 ----------

def test_new_buffer_is_empty():
    rb = RingBuffer(3)
    assert len(rb) == 0
    assert rb.is_empty()
    assert not rb.is_full()


@pytest.mark.parametrize("bad", [0, -1])
def test_bad_capacity_raises(bad):
    with pytest.raises(ValueError):
        RingBuffer(bad)


def test_fifo_order():
    rb = RingBuffer(3)
    rb.push(1)
    rb.push(2)
    rb.push(3)
    assert rb.pop() == 1
    assert rb.pop() == 2
    assert rb.pop() == 3


def test_pop_empty_raises():
    rb = RingBuffer(2)
    with pytest.raises(IndexError):
        rb.pop()


def test_peek_does_not_remove():
    rb = RingBuffer(2)
    rb.push("x")
    assert rb.peek() == "x"
    assert len(rb) == 1


def test_peek_empty_raises():
    with pytest.raises(IndexError):
        RingBuffer(2).peek()


def test_push_when_full_raises():
    rb = RingBuffer(2)
    rb.push(1)
    rb.push(2)
    assert rb.is_full()
    with pytest.raises(BufferFullError):
        rb.push(3)
    assert len(rb) == 2  # failed push must not change anything


def test_wraparound():
    # This is the test that catches most bugs.
    rb = RingBuffer(3)
    rb.push(1)
    rb.push(2)
    rb.push(3)
    assert rb.pop() == 1
    assert rb.pop() == 2
    rb.push(4)  # these two writes wrap to the front of the array
    rb.push(5)
    assert [rb.pop() for _ in range(3)] == [3, 4, 5]
    assert rb.is_empty()


def test_capacity_one():
    rb = RingBuffer(1)
    rb.push("a")
    assert rb.is_full()
    assert rb.pop() == "a"
    rb.push("b")
    assert rb.pop() == "b"


def test_none_is_a_valid_item():
    rb = RingBuffer(2)
    rb.push(None)
    assert len(rb) == 1
    assert rb.pop() is None


def test_many_cycles():
    rb = RingBuffer(4)
    for i in range(1000):
        rb.push(i)
        assert rb.pop() == i
    assert rb.is_empty()


# ---------- Level 2 ----------

def test_overwrite_drops_oldest():
    rb = RingBuffer(3, overwrite=True)
    for i in range(1, 6):  # push 1..5 into capacity 3
        rb.push(i)
    assert len(rb) == 3
    assert rb.to_list() == [3, 4, 5]
    assert rb.pop() == 3


def test_to_list_oldest_to_newest_after_wrap():
    rb = RingBuffer(3)
    rb.push("a")
    rb.push("b")
    rb.pop()
    rb.push("c")
    rb.push("d")
    assert rb.to_list() == ["b", "c", "d"]


def test_to_list_does_not_change_buffer():
    rb = RingBuffer(2)
    rb.push(1)
    rb.to_list()
    assert len(rb) == 1
def test_overwrite_many_times():
    rb = RingBuffer(3, overwrite=True)
    for i in range(1, 8):
        rb.push(i)
    assert rb.to_list() == [5, 6, 7]
    assert rb.pop() == 5