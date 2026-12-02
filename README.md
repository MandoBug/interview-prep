# interview-prep

Practical coding, debugging and performance drills for software engineering interviews.
Each problem is one class in one file, with a pytest file next to it.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Run tests

```bash
pytest                                  # everything
pytest practical/01_ring_buffer -v      # one problem
pytest -x                               # stop at first failure
pytest -k wraparound                    # only tests whose name matches
```

## Problems

| # | Problem | Status |
|---|---------|--------|
| 01 | Ring buffer | in progress |
| 02 | LRU cache | todo |
| 03 | Rate limiter | todo |
| 04 | Log parser | todo |
| 05 | Retry with backoff | todo |
| 06 | Producer/consumer queue | todo |

## Loop for every problem

1. Read the spec. Write down 3 clarifying questions.
2. Run the tests. Watch them fail.
3. Make Level 1 pass. Commit.
4. Make Level 2 pass. Commit.
5. Say the time and space complexity out loud.
