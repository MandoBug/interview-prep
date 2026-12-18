# 01 · the interview + RADIO

lesson 1 of my system design prep. dec 16, 2026.

## what it's actually testing

can i take a vague prompt, ask the right questions, and get a simple working design (an MVP) on the board? and can i explain why i picked each piece and what it costs me?

the interviewer is basically asking: *could this person get an MVP off the ground?*

## RADIO (the 5 steps, every time)

| step | time | what i do | done when i have |
|---|---|---|---|
| **R**equirements | ~7 min | main objects, access patterns ("given X, get Y"), speed / downtime / what can't be lost, scale | functional reqs, non-functional reqs, rough scale. **check in** |
| **A**PI + data | ~7 min | tables with key fields only, one endpoint per access pattern, page every list | 2-4 tables, 3-5 one-line endpoints |
| **D**esign | ~13 min | start client -> server -> db. add a box only when a requirement needs it. reason + downside for every box | box diagram, trace 1 read + 1 write. **check in** |
| **I**terate | ~13 min | what breaks first at 10x? server dies, db down, same request twice | 2-3 fixes added to the diagram |
| **O**utro | ~5 min | read path, write path, main trade-off, what i'd add | a 30 sec summary |

first 3 questions for any prompt:
1. **features:** which 2-3 should i focus on?
2. **scale:** how many users? more reads or writes?
3. **speed:** how fast should it load? ok if new stuff shows up a few sec late?

every question should change something i draw.

## worked example: my LC Tracker at 100k users

**R:** link a leetcode account, recent solves (paged), stats by topic, recommendations. dashboard < 300ms, new solves can lag a few min, never lose a solve.

```
100k users x 2 solves/day = 200k writes/day
200k / ~100k sec per day   = ~2 writes/sec
views ~10x that            -> read heavy
```

**A:**
```
users       (id, lc_username)
problems    (id, title, difficulty, topics)
submissions (id, user_id, problem_id, solved_at)

POST /users
GET  /users/{id}/submissions?limit=50&cursor=...
GET  /users/{id}/stats
GET  /users/{id}/recommendations
```

**D:** postgres cuz the data is relational and writes are only ~2/sec. downside: harder to scale writes later.

```mermaid
flowchart LR
    client[client] --> lb[load balancer] --> api[api servers x3]
    api --> cache[(cache)]
    api --> db[(postgres)]
    pollers[pollers] --> lc[leetcode]
    pollers --> q[[queue]] --> writers[writers] --> db
```

**I:** what breaks first
- leetcode rate limits us (~170 calls/sec) -> poll active users more, idle users less, back off on 429
- a writer crashes -> msg stays in the queue, insert skips dupes (`ON CONFLICT DO NOTHING`), so retries are safe
- postgres goes down -> queue holds everything, writers retry w/ backoff
- stale cache -> writer clears that user's stats + short TTL as backup

**O:** reads go through a LB to stateless api servers on postgres + cache. writes come in through pollers + a queue so nothing gets lost. trade-off: freshness for safety.

## mindset

- there's no single right design. steer toward what i know (queues, retries, pipelines)
- **why > what.** keep it simple, go broad before deep
- never a bare "i don't know"

things to say:
- choosing: *"i'll go with __ because __. the downside is __"*
- don't know: *"haven't used it directly. my guess is __ because __. is that the direction you mean?"*
- disagree: *"okay, sorry, but i think __ might be a problem because __"*
- out of time: *"i'll skip __ for now and come back if we have time"*

## mistakes i made on the quiz

- answers way too long. practice saying it in 2 sentences
- forgot **scale** belongs in R
- A is one line per endpoint, not JSON. picking the db happens in D
- asked about the audience's age for instagram. doesn't change anything i'd draw

---
source: [interviewing.io system design guide](https://interviewing.io/guides/system-design-interview), parts 1-3
