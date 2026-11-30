#!/usr/bin/env python3
"""Reference-bot proxy (AGGRESSIVE variant).

Identical to the baseline reference proxy, but it points at the server's
/move/aggressive endpoint. That variant reaches for multi-card clues: it is
stronger when it connects two or three cards at once, but also more likely to
point at an enemy card or the assassin. It is offered for practice only and is
NOT a graded opponent.

As with the baseline proxy, all the Codenames logic lives on the server, so
there is nothing to learn by reading this file. Drop this folder in your
students/ directory to practice against the aggressive bot.

Point it at the server with the REFBOT_URL environment variable (or edit
DEFAULT_URL below). If the server needs a token, set REFBOT_TOKEN.

    REFBOT_URL=http://ounppm.eecs.ohio.edu:8888/move/aggressive python3 proxy.py
"""
import os
import sys
import urllib.request

DEFAULT_URL = "http://ounppm.eecs.ohio.edu:8888/move/aggressive"
TIMEOUT_SECONDS = 15


def main():
    url = os.environ.get("REFBOT_URL", DEFAULT_URL)
    token = os.environ.get("REFBOT_TOKEN", "")

    body = sys.stdin.buffer.read()
    req = urllib.request.Request(url, data=body, method="POST")
    req.add_header("Content-Type", "application/json")
    if token:
        req.add_header("X-Refbot-Token", token)

    with urllib.request.urlopen(req, timeout=TIMEOUT_SECONDS) as resp:
        sys.stdout.buffer.write(resp.read())


if __name__ == "__main__":
    main()
