#!/usr/bin/env python3
"""Reference-bot proxy.

This is the whole bot: it reads one move request on stdin, forwards it to the
course's reference server, and prints the server's reply on stdout. All the
actual Codenames logic lives on the server, so there is nothing to learn by
reading this file. Drop this folder in your students/ directory to practice
against the reference bot.

Point it at the server with the REFBOT_URL environment variable (or edit
DEFAULT_URL below). If the server needs a token, set REFBOT_TOKEN.

    REFBOT_URL=http://ounppm.eecs.ohio.edu:8188/move python3 proxy.py

The same command works for both the spymaster and the operative: the request
says which role it is, and the server answers accordingly (see team.json).
"""
import os
import sys
import urllib.request

DEFAULT_URL = "http://ounppm.eecs.ohio.edu:8888/move"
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
