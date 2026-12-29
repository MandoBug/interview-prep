# 03 · prometheus + alertmanager + grafana

lesson 3 of learning [narrative radar](https://github.com/MandoBug/narrative-radar) well enough to explain it without notes. dec 28, 2026.

short version: **prometheus checks, alertmanager tells me, grafana draws.**

```mermaid
flowchart LR
    ingester[ingester] & worker[worker] -->|health numbers| prometheus[(prometheus)]
    prometheus -->|a rule broke| alertmanager[alertmanager] --> discord[discord]
    prometheus --> grafana[grafana]
    postgres[(postgres)] -->|mentions| grafana
```

## prometheus

every 15 seconds it asks my ingester and worker for their numbers, and saves them over time. then it checks 3 rules:

| rule | breaks when |
|---|---|
| IngesterStopped | no new posts reached redpanda |
| WorkerStopped | the worker hasn't finished a post |
| DashboardBehind | the newest finished post is over 5 minutes old |

```yaml
# prometheus/alerts.yml
- alert: IngesterStopped
  expr: (sum(increase(radar_posts_saved_total[3m])) or vector(0)) == 0
  for: 2m
```

so it's 0 posts in the last 3 minutes, and still 0 for 2 more. it waits so one short quiet spell doesn't message me.

**why count posts instead of checking if it's up?** my dashboard went quiet for 3 minutes once while every container said it was up. up means running, not that data is moving.

## alertmanager

sends the discord message when a rule breaks, and another one when it's fixed.

**real moment:** i turned the ingester off on purpose. discord told me about 5 and a half minutes later, with both the ingester and worker alerts. the worker was fine, it just had nothing to read. so with two alerts i start at the front of the pipeline.

## grafana

only draws. mentions come from postgres, health numbers come from prometheus.

i have two:
- **mine:** everything, including the posts
- **public:** the 6 names and how many people, no posts or accounts

i attacked my own public page by sending it sql. it could count people but it couldn't read posts, cuz its database login can only read counts. the lock is in postgres, not in grafana.

## mistakes i made on the quiz

- said health numbers are in postgres. **health numbers are in prometheus, mentions are in postgres**
- wanted to check the worker first when both alerts fire. the ingester feeds it, so **check the ingester first**
- said prometheus checks grafana too. it only asks the ingester and worker
