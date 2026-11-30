# Reference bot

The reference bot is the baseline you play against. It uses static word vectors
(GloVe) and cosine similarity — no LLM, no API quota. It's an honest one-shot
baseline: the obvious approach, with no hand-tuning. You should be able to beat
it.

You never get its code or its vectors. It runs on the course server, and you
reach it through the tiny proxy in this folder — `proxy.py` just forwards one
move request to the server and prints the reply, so there is nothing else to
read.

## Practice against it

Copy this folder into your `students/` directory, then run a match:

```sh
cp -r examples/reference students/reference
go run ./cmd/match --log_dir logs your_team reference
```

`your_team` is your own bot's folder under `students/`. The proxy already points
at the course server, so there is nothing to configure.

## Aggressive variant (optional, ungraded)

There is also a bolder opponent in `examples/reference-aggressive/`. It uses the
same vectors but reaches for multi-card clues (counts of 2 and 3) instead of the
baseline's one-card-at-a-time play, so it finishes much faster when its clues
connect — and it takes more risk. It is offered **for practice only; it is not a
graded opponent.** Use it the same way:

```sh
cp -r examples/reference-aggressive students/reference-aggressive
go run ./cmd/match --log_dir logs your_team reference-aggressive
```
