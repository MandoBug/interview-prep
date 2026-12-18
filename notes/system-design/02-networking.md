# 02 · networking basics

lesson 2 of my system design prep. dec 17, 2026.

## what happens when i type a url

```mermaid
sequenceDiagram
    participant B as browser
    participant D as dns resolver
    participant S as server
    Note over B: check cache for the ip first
    B->>D: where is lcdashboard.live?
    Note over D: asks root, then .live, then the domain's name server
    D-->>B: 203.0.113.7
    B->>S: SYN
    S-->>B: SYN-ACK
    B->>S: ACK
    Note over B,S: tcp connection open (port 443)
    B->>S: tls hello
    S-->>B: certificate + keys
    Note over B,S: encrypted from here (https)
    B->>S: GET /
    S-->>B: 200 OK + html
    Note over B,S: connection stays open, next requests skip all the setup
```

60 sec version: cache -> dns -> tcp handshake -> tls -> GET over https -> html/js/css/api on the same connection -> keep-alive.

if the server is 50 ms away that's ~4 round trips = **~200 ms before the first byte**, then ~50 ms per request after. first load is slower cuz of the setup + nothing is cached yet (dns, js, css, images).

## the 4 layers

| layer | job | mail analogy |
|---|---|---|
| HTTP | what i'm asking for (GET /submissions) | the letter |
| TLS | encryption. http + tls = https | sealed envelope |
| TCP / UDP | how delivery behaves + ports | tracked mail / postcards |
| IP | addresses + routing. best effort, can drop or reorder | street address (port = apartment #) |

## TCP vs UDP

**the question:** if a piece of data is lost or late, is it still worth having? yes = TCP, no = UDP.

| | TCP | UDP |
|---|---|---|
| promise | every byte, in order | none, fire and forget |
| lost packet | resent. later data waits for it | just gone |
| use for | apis, db connections, payments, file transfer | video/voice calls, game positions, dns |

side note: http/3 runs on udp (QUIC) and adds its own reliability on top.

## real-time updates

| option | how | good for |
|---|---|---|
| polling | client asks every few sec | simple dashboards (lc tracker basically does this) |
| long polling | server holds the request until there's news | old chat fallback |
| SSE | server streams to client, one way | live scores, notifications |
| websockets | one open connection, both sides send anytime | chat, games, shared docs |

downside of websockets: every open connection uses server memory and ties a user to one server, which makes scaling harder.

## my rrees nodes: TCP

pi nodes sample at 7,680 Hz and buffer up to 512 MB locally when the server falls behind. that buffer means losing samples isn't ok. the data rate is tiny (~30 KB/s per channel at 4 bytes/sample), and gaps would break the phasor/anomaly math. udp only makes sense for a live-only view where the latest value is all that matters.

## mistakes i made on the quiz

- skipped the tcp handshake and mixed it into tls. tcp opens the connection first, tls encrypts it after
- picked udp for rrees and ignored the buffer. **read the prompt for clues**
- asked for 2 reasons, gave 1 (forgot caching)
