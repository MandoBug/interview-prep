# 01 · the map

lesson 1 of learning [narrative radar](https://github.com/MandoBug/narrative-radar) well enough to explain it without notes. dec 24, 2026.

## path of one post

someone on bluesky posts about tesla. how does it end up on my chart?

```mermaid
flowchart LR
    jetstream[jetstream] --> ingester[ingester]
    subgraph home[my home server]
        ingester --> redpanda[(redpanda)] --> worker[worker] --> postgres[(postgres)] --> grafana[grafana]
    end
```

| stop | job |
|---|---|
| jetstream | bluesky's live stream of public posts |
| ingester | my python program. takes every post and puts it in redpanda |
| redpanda | holds posts in line for up to 3 days |
| worker | my other python program. finds the names (tesla, spacex...) |
| postgres | saves each mention |
| grafana | draws the chart |

## the helpers

| tool | job |
|---|---|
| docker | packs each program |
| kubernetes | restarts what dies |
| prometheus | watches the numbers, alerts go to discord |
| github actions | tests my code (runs on github, not my server) |
| argo cd | updates my server after i merge |
| dbt | counts each finished day |

## jetstream vs ingester

jetstream is the radio station, the ingester is my radio. it takes in everything, about 45 posts a second, and doesn't look for names.

**real moment:** i turned the ingester off for 3 minutes. when it came back it checked the newest posts in redpanda to find its place, asked jetstream to continue from there, and caught up about 7,500 posts in 10 seconds. no minutes were missing.

## mistakes i made on the quiz

- called the ingester "my storage". it only delivers, **redpanda stores**
- said argo cd restarts the whole system. it only replaces what changed
- forgot docker and dbt when i drew it from memory
