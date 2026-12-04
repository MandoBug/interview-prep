"""
Problem 02: LRU Cache (least recently used)

Build a fixed-size key/value cache. When it is full and a new key comes in,
throw out the key that was used the longest time ago.

Level 1
- LRUCache(capacity)      -> capacity must be a positive int, else ValueError
- get(key, default=None)  -> value if key is in the cache, else default.
                             A hit makes that key the MOST recently used.
- put(key, value)         -> insert or update. Either way the key becomes the
                             MOST recently used. If a NEW key makes the cache go
                             over capacity, evict the LEAST recently used key.
- len(cache)              -> number of keys stored
- key in cache            -> True/False. Does NOT change recency.
- keys()                  -> list of keys from LEAST to MOST recently used

Level 2 (the follow-up)
- delete(key)             -> remove key, return True. Return False if missing.
- stats()                 -> {"hits": int, "misses": int, "evictions": int}
                             (only get() counts hits and misses)
- LRUCache(capacity, on_evict=fn) -> call fn(key, value) every time a key is
                             evicted for space (not on delete)

Target: get, put, delete are O(1). keys() is O(n).
Rules: no collections.OrderedDict, no functools.lru_cache.
"""
class Node:
    def __init__(self, key=None, val=None):
        #generates a node, with no next or prev node no key and no val
        #essentially an empty node if no key and val is sent into the class
        self.key = key
        self.val = val
        self.prev = None
        self.next = None
        
class LRUCache:
    def __init__(self, capacity, on_evict=None):
        if capacity <= 0:
            raise ValueError("capacity needs to be positive")
        self.left = Node() #oldest side
        self.right = Node() #newest side
        self.left.next = self.right #links both ways 
        self.right.prev = self.left # left <-> right (empty to begin with)
        self.cap = capacity
        self.dict = {}
        self.hits = 0
        self.misses = 0
        self.evictions = 0
        self.on_evict = on_evict
    #Helpers
    def _remove(self, node):
        #works for every and any node exluding the left and right dummy nodes
        node.prev.next = node.next
        node.next.prev = node.prev
        
    def _add_newest(self, node):
        L = self.right.prev
        L.next = node
        node.prev = L
        node.next = self.right
        self.right.prev = node
        
    #original
    def get(self, key, default=None):
        #get is simple first check if its even in the dict
        if key not in self.dict:
            self.misses += 1
            return default
        #now we know it is, otherwise grab the node and move it to the front
        grab = self.dict[key] #grab the node
        self._remove(grab) #remove it from curr pos
        self._add_newest(grab) #move it to the front
        self.hits += 1
        return grab.val
    def put(self, key, value):
        #first thing is to check if the key already exists
        if key in self.dict:
            self._remove(self.dict[key]) #remove it
            new = Node(key, value) #create the node
            self.dict[key] = new #update key -> new node
            self._add_newest(new) #add it to the front
            return
        #next is we know its not in the dict so check if its full
        if len(self.dict) == self.cap:
            #node 
            node = self.left.next
            key_to_remove = node.key
            del self.dict[key_to_remove]
            self._remove(node) #.next to remove the oldest node
            self.evictions += 1
            if self.on_evict is not None:
                self.on_evict(node.key, node.val)
        #now we cleared up space add the new node to the end
        new = Node(key, value) #create the node
        self.dict[key] = new #update val
        self._add_newest(new) #add it to the front
        
    def __len__(self):
        return len(self.dict)

    def __contains__(self, key):
        return key in self.dict

    def keys(self):
        #list of keys from LEAST to MOST recently used
        l = []
        cur = self.left.next
        while cur != self.right:
            l.append(cur.key)
            cur = cur.next
        return l
    def delete(self, key):
        #remove key, return True. Return False if missing.
        if key not in self.dict:
            return False
        else:
            self._remove(self.dict[key])#this is the node to remove
            del self.dict[key]
            return True

    def stats(self):
        #{"hits": int, "misses": int, "evictions": int}
        #                    (only get() counts hits and misses)
        return {"hits": self.hits, "misses": self.misses, "evictions": self.evictions}

if __name__ == "__main__":
    c = LRUCache(2)
    c.put("a", 1)
    c.put("b", 2)
    c.get("a")          # a is now most recent
    c.put("c", 3)       # evicts b
    assert c.keys() == ["a", "c"]
    print("smoke test passed")
