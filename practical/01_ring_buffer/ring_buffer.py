"""
Problem 01: Ring Buffer (fixed-size circular queue)

Build a fixed-capacity FIFO buffer.

Level 1
- RingBuffer(capacity) -> capacity must be a positive int, else ValueError
- push(item)  -> add to the back. If full, raise BufferFullError
- pop()       -> remove and return the oldest item. If empty, raise IndexError
- peek()      -> return the oldest item without removing it. If empty, raise IndexError
- len(buf)    -> number of items stored
- is_empty(), is_full()

Level 2 (the "follow-up" an interviewer adds after Level 1 works)
- RingBuffer(capacity, overwrite=True) -> when full, push() drops the OLDEST
  item to make room instead of raising
- to_list()   -> items from oldest to newest

Target: every operation is O(1) (to_list is O(n)). No list.pop(0), no deque.
"""


class BufferFullError(Exception):
    pass


class RingBuffer:
    def __init__(self, capacity, overwrite=False):
        raise NotImplementedError

    def push(self, item):
        raise NotImplementedError

    def pop(self):
        raise NotImplementedError

    def peek(self):
        raise NotImplementedError

    def __len__(self):
        raise NotImplementedError

    def is_empty(self):
        raise NotImplementedError

    def is_full(self):
        raise NotImplementedError

    def to_list(self):
        raise NotImplementedError


if __name__ == "__main__":
    # CoderPad style: no pytest, just a quick smoke test you can run with
    #   python ring_buffer.py
    rb = RingBuffer(3)
    rb.push("a")
    rb.push("b")
    assert rb.pop() == "a"
    print("smoke test passed")
