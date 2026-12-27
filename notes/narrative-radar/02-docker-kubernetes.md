# 02 · docker + kubernetes

lesson 2 of learning [narrative radar](https://github.com/MandoBug/narrative-radar) well enough to explain it without notes. dec 26, 2026.

short version: **docker packs it, kubernetes keeps it running.**

## docker

packs a program with everything it needs, so it runs the same anywhere.

```mermaid
flowchart LR
    dockerfile[dockerfile<br/>the recipe] -->|build| image[image<br/>sealed package]
    image -->|run| ingester[ingester container<br/>python ingest.py]
    image -->|run| worker[worker container<br/>python worker.py]
```

- **image:** python + my libraries + my code. just sits there
- **container:** a running copy of the image
- my ingester and worker come from the **same image**, just started with a different command
- without it i'd install and fix every program by hand on the mini pc

how i think about it: the image is tools in a shed, the container is a tool actually running.

## kubernetes

a manager for containers. i write down what should be running and it keeps making that true. i use k3s, the small version.

```yaml
# k8s/worker.yaml
replicas: 1   # there should always be 1 worker
```

```mermaid
flowchart LR
    dies[worker dies] --> check[kubernetes checks:<br/>list says 1, running 0] --> new[new worker]
    image[image] -->|fresh copy| new
```

**real moment:** i deleted the worker on purpose. a new one was running in 2 seconds. it picked up where the old one stopped, cuz the bookmark (offset) lives in redpanda, not in the worker.

## my 8 pods

a pod is the smallest thing kubernetes runs. for me it's one program each.

| type | why | mine |
|---|---|---|
| StatefulSet | keeps data, gets the same disk back | redpanda, postgres, prometheus |
| Deployment | easy to replace | ingester, worker, alertmanager, grafana (mine), grafana (public) |

## why kubernetes on one machine?

i didn't need it. docker compose was enough at this size, and it brought all 4 containers back after a reboot too. i used kubernetes to learn how real teams run things. what it adds: easier scaling, safer updates, and argo cd can control it.

when i moved over i counted the mentions: 14,683 before, 14,683 after.

## mistakes i made on the quiz

- said there's a spare worker waiting, twice. **there is no spare.** a new one gets made from the image
- said compose does everything kubernetes does. then why switch? say "it was enough at this size"
- wrote that kubernetes is "just docker + replacements". it replaced docker *compose*, and it still runs the same images
