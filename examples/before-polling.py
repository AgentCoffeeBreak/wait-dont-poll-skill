"""BEFORE — the polling loop (anti-pattern).

The agent stays in-session for the whole wait: every empty re-check costs
tokens, the context window is held hostage, and if the session or process
ends before the endpoint recovers, the wait is silently lost.
"""
import time

import httpx

URL = "https://example.com/health"

while True:
    try:
        if httpx.get(URL, timeout=10).status_code == 200:
            break  # finally — after burning a model turn per check
    except httpx.HTTPError:
        pass
    time.sleep(60)  # ...for minutes or hours, inside a live session

print("Endpoint is back — now the agent can continue.")
