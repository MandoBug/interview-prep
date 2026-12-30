# 04 · redpanda

lesson 4 of learning [narrative radar](https://github.com/MandoBug/narrative-radar) well enough to explain it without notes. dec 29, 2026.

short version: **a queue plus a log.** posts wait in line, and reading one doesn't remove it. it works like kafka but it's lighter.

```mermaid
flowchart LR
    ingester[ingester] -->|every post| p1 & p2 & p3
    subgraph redpanda[redpanda, keeps 3 days]
        p1[(partition 1)]
        p2[(partition 2)]
        p3[(partition 3)]
    end
    p1 & p2 & p3 --> worker[worker] -->|only the 6 names| postgres[(postgres)]
```

## partitions

3 lanes. posts from the same account always go to the same one:

```python
# ingest.py
producer.produce(
    TOPIC,
    # Same account, same partition, so a delete never gets ahead of its post.
    key=event["did"],
```

redpanda only keeps order inside a partition, so this keeps each account's posts in order. the downside is that one very busy account can fill up one lane.

## the bookmark

the offset says how far the worker has read in each partition. it's saved in **redpanda**, not in the worker.

so if the worker dies, a new one starts from the last bookmark. it might repeat a few posts, but it never skips any. the key in postgres (post address + name) ignores the repeats.

## real moment

about 13% of my mentions were old posts. jetstream sometimes sends an account's whole history again, so posts from 2024 looked new.

1. added a filter to the worker: skip anything written more than a day before jetstream saw it
2. moved the bookmark back to the start
3. replayed about 1.25 million posts in about 45 seconds

mentions went from 2,160 to 1,885. i could only fix the past cuz redpanda still had every post.

## more workers

one worker per partition. i tried 3 on purpose, each got its own lane and nothing was left waiting. i run 1 now.

a 4th would sit idle. to use it i'd need a 4th partition first.

## mistakes i made on the quiz

- put the filter in the ingester. **it's in the worker.** the ingester and redpanda keep everything
- said redpanda stops duplicates. the key in postgres does that
- said a new partition gets made when i add a 4th worker. it doesn't, the 4th just sits there
