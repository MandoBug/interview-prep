# interview-prep

Where I practice for interviews and keep my notes. It has coding practice, system design, and notes on the projects I build.

| Folder | What's in it |
|--------|--------------|
| [practical](practical) | classes I build from scratch, with tests |
| [drills](drills) | broken code I debug until the tests pass |
| [notes/system-design](notes/system-design) | system design, one topic at a time |
| [notes/narrative-radar](notes/narrative-radar) | how each tool in my main project works |

## Coding practice

It's not LeetCode puzzles. It's stuff like caches, buffers, and rate limiters, the way real practical rounds work. Level 1 is the core, and Level 2 is the follow-up an interviewer would add.

| # | Problem | What it practices | Status | Notes |
|---|---------|-------------------|--------|-------|
| 01 | [Ring buffer](practical/01_ring_buffer) | circular array, % wrap, edge cases | done | [day 1](notes/Day01_Ring_Buffer.pdf) |
| 02 | [LRU cache](practical/02_lru_cache) | dict + doubly linked list, O(1) eviction, callbacks | done | [day 2](notes/Day02_LRU_Cache.pdf) |
| 03 | Rate limiter | token bucket, time-based logic | next | |
| 04 | Log parser | parsing messy input, counting, sorting | todo | |
| 05 | Retry with backoff | exponential backoff, jitter, failure handling | todo | |
| 06 | Producer / consumer queue | threads, locks, blocking queues | todo | |

**Debugging drills:** [01 log stats](drills/01_log_stats)

## System design

| # | Topic |
|---|-------|
| 01 | [The interview + RADIO](notes/system-design/01-interview-radio.md) |
| 02 | [Networking basics](notes/system-design/02-networking.md) |
| 03 | [APIs](notes/system-design/03-apis.md) |
| 04 | [Message queues + batch vs streaming](notes/system-design/04-message-queues.md) |

## Project notes

[Narrative Radar](https://github.com/MandoBug/narrative-radar) is my live pipeline that shows when people suddenly start talking about a brand on Bluesky. I'm going through it one tool at a time until I can explain all of it without notes.

| # | Topic |
|---|-------|
| 01 | [The map](notes/narrative-radar/01-the-map.md) |
| 02 | [Docker + Kubernetes](notes/narrative-radar/02-docker-kubernetes.md) |
| 03 | [Prometheus + Alertmanager + Grafana](notes/narrative-radar/03-prometheus-alertmanager-grafana.md) |
| 04 | [Redpanda](notes/narrative-radar/04-redpanda.md) |

Most notes end with the mistakes I made on the quiz, so I don't make them twice.

## Running the tests

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

pytest                                  # everything
pytest practical/02_lru_cache -v        # one problem
```