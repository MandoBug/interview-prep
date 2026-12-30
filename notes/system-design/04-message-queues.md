# 04 · message queues + batch vs streaming

lesson 4 of my system design prep. dec 29, 2026.

short version: **put the slow work in a line and answer right away.**

## example: uploading a video

making all the smaller versions of a video takes minutes. the app still says "got it, processing" right away.

```mermaid
flowchart LR
    phone[phone] -->|video| server[server]
    server -->|got it| phone
    server -->|job| queue[[queue]] --> workers[workers]
    workers -->|failed 3 times| dead[(dead letter queue)]
```

why bother:
- one side can be slow or stop, and the other keeps going
- a big rush waits in line instead of crashing things
- i can add workers to go faster

## queue vs log

| | queue | log |
|---|---|---|
| when it's done | the job is gone | it stays for a while |
| good for | jobs i do once, like a video or an email | events i might read again |
| example | the video upload | redpanda in my [narrative radar](https://github.com/MandoBug/narrative-radar) |

## dead letter queue

where a job goes after it fails a few times. without it, one broken video keeps crashing the worker and blocks everything behind it.

radar doesn't have one. my chess coach project does the same thing in a simpler way, a game that fails 3 times gets marked `failed`.

## batch vs streaming

| | streaming | batch |
|---|---|---|
| how | handle each thing as it comes in | wait, then do it all at once |
| in radar | the worker, so i see a spike in minutes | dbt, counts each finished day at night |
| pick it when | i need it in minutes | i can wait. it's simpler |

example: a brand wants an alert when people suddenly talk about them (streaming) and a report every monday (batch).

## when to skip the queue

it's one more thing to run, and answers come later. i wanted redpanda in my chess project too, but chess.com already keeps my games. if a run fails i can just ask again.

## mistakes i made on the quiz

- forgot the name **dead letter queue** and had to look
- said batch works cuz they only want it monday. true, but also say **it's simpler**
