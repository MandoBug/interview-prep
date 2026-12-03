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
        if capacity <= 0:
            raise ValueError("Capacity must be positive")
        self.buf = [None]*capacity #fixed size
        self.cap = capacity
        self.head = 0 #oldest item implemented
        self.size = 0 #current amount of things in our array,,, size = cap means full
        self.overwrite = overwrite #mode instead of erroring when full to overwrite oldest
            
    def push(self, item):
        #pop here is moving the head and shrinking the size
        if self.size == self.cap and not self.overwrite:
            raise BufferFullError("buffer is full") #Level 2 will change this
        elif self.size == self.cap and self.overwrite:
            tail = (self.head + self.size) % self.cap #circular array formula to get index
            self.buf[tail] = item
            self.head = (self.head + 1) % self.cap #wraps if head is at the last slot
        else:
            tail = (self.head + self.size) % self.cap #circular array formula to get index
            self.buf[tail] = item
            self.size += 1
        #dont move head here because head marks oldest item, we move head on pop
        #size increases cuz we appended, and tail moves since size increased
        
    def pop(self):
        #okay edge cases i think of first, if size == 0 then we dont have anything to pop
        if self.size == 0:
            raise IndexError("nothing to pop")
        #okay now we know we can pop
        #save before removing cuz we need to return this at the end 
        removed = self.buf[self.head]
        self.buf[self.head] = None #set to none IF overwrite is off essentially 
        self.size -= 1 #since we popped size shrinks 
        
        self.head = (self.head + 1) % self.cap #wraps if head is at the last slot
        return removed
    
    def peek(self):
        #peek()      -> return the oldest item without removing it. If empty, raise IndexError
        #oldest item here is the head, return only that if it is not None
        if self.size == 0: #changed this wasnt thinking when i did the self.buf 
            raise IndexError("buffer is empty")
        return self.buf[self.head] #has a val
    
    def __len__(self):
        #len(buf)    -> number of items stored
        return self.size #handles case where size = 0 
    
    def is_empty(self):
        return not self.size #returns true if size == 0 else False

    def is_full(self):
        return self.size == self.cap
        

    def to_list(self):
        l = []
        for i in range(self.size):
            l.append(self.buf[(self.head + i)% self.cap])

        return l

if __name__ == "__main__":
    # CoderPad style: no pytest, just a quick smoke test you can run with
    #   python ring_buffer.py
    rb = RingBuffer(3)
    rb.push("a")
    rb.push("b")
    assert rb.pop() == "a"
    print("smoke test passed")
