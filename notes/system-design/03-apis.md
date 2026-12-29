# 03 · apis

lesson 3 of my system design prep. dec 28, 2026.

an api is how one program asks another for something. my [narrative radar](https://github.com/MandoBug/narrative-radar) project uses two:

| who | says | method |
|---|---|---|
| prometheus -> ingester | give me your numbers | GET |
| alertmanager -> discord | post this message | POST |

radar has no api of its own. my LC Tracker does.

## methods

| method | does | safe to repeat? |
|---|---|---|
| GET | reads | yes |
| POST | creates | no |
| PUT | replaces | yes |
| PATCH | changes part | depends |
| DELETE | removes | yes |

## idempotent

doing it twice ends the same as doing it once. it matters cuz requests get lost and programs try again.

asking for the numbers twice changes nothing. posting a message twice makes two messages.

the fix for POST is an **idempotency key**. example: i post a photo and the request times out.

```mermaid
sequenceDiagram
    participant P as phone
    participant S as server
    P->>S: POST photo, key 7f3
    Note over S: saves photo + key
    S--xP: reply gets lost
    P->>S: POST photo, same key 7f3
    Note over S: seen 7f3, don't save again
    S-->>P: ok, here's your post
```

- a timeout doesn't tell me if the photo was saved. with the key it doesn't matter
- the phone makes the key **once** and sends the same one on every retry
- radar does the same thing. the primary key (post address + name) ignores repeats

## rest vs rpc vs graphql

| style | looks like | pick it for |
|---|---|---|
| REST | `GET /submissions` | most apps. my LC Tracker uses it |
| RPC | `GetRecentSolves(42)` | fast calls between my own services |
| GraphQL | client lists the fields it wants | many screens that need different data. leetcode uses it |

default to REST unless there's a reason not to.

## long lists

never send the whole list, send pages.

- **offset:** "give me page 2". if 3 new posts came in, everything moved down by 3 and i see 3 repeats
- **cursor:** "give me what comes after post 96". new posts don't matter

a feed that keeps changing = cursor.

## mistakes i made on the quiz

- used to think idempotent means unique. it means **safe to repeat**
- said use a key, but forgot the retry has to send the **same** key
- picked REST for the feed but never said how to load the next page. **cursor**
