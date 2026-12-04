# interview-prep
 
My repo for practical coding problems. Each one is a class I build from scratch, with tests, the way real practical rounds work. It's not LeetCode puzzles, it's stuff like caches, buffers, and rate limiters.
 
Every problem has 2 levels. Level 1 is the core, and Level 2 is the follow-up an interviewer would add once Level 1 works.
 
## Problems
 
| # | Problem | What it practices | Status | Notes |
|---|---------|-------------------|--------|-------|
| 01 | [Ring buffer](practical/01_ring_buffer) | circular array, % wrap, edge cases | done | [day 1](notes/Day01_Ring_Buffer.pdf) |
| 02 | [LRU cache](practical/02_lru_cache) | dict + doubly linked list, O(1) eviction, callbacks | done | [day 2](notes/Day02_LRU_Cache.pdf) |
| 03 | Rate limiter | token bucket, time-based logic | next | |
| 04 | Log parser | parsing messy input, counting, sorting | todo | |
| 05 | Retry with backoff | exponential backoff, jitter, failure handling | todo | |
| 06 | Producer / consumer queue | threads, locks, blocking queues | todo | |
 
## Layout
 
```
practical/    one folder per problem: the class + its tests
notes/        my notes for each problem: how it works + annotated code
```
 
## Running it
 
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
 
pytest                                  # everything
pytest practical/02_lru_cache -v        # one problem
pytest -q --tb=line                     # short output
```
 
## How I work each problem
 
1. Read the spec and ask clarifying questions
2. Run the tests and watch them all fail
3. Get Level 1 passing, commit
4. Get Level 2 passing, commit
5. Look for an edge case the tests miss and add a test for it
6. Say the time and space complexity out loud
 