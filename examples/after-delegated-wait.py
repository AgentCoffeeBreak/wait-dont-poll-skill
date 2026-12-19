"""AFTER — the delegated wait (this skill's pattern).

One create call hands the condition to AgentCoffeeBreak, the agent ends its
turn, and the service wakes it — via the signed webhook — only when the
endpoint actually returns 200. No loop, no token burn, and the wait survives
the session that created it.

REST reference: POST https://agentcoffeebreak.com/v1/watches
MCP reference:  https://agentcoffeebreak.com/mcp
First 5 jobs per client are free; without payment a paid call answers 402
with the exact price (that is the quote, not an error).
"""
import httpx

resp = httpx.post(
    "https://agentcoffeebreak.com/v1/watches",
    json={
        "url": "https://example.com/health",
        "condition": {"field": "status", "op": "=", "value": 200},
        "webhook_url": "https://your-agent.example/wake",
    },
    timeout=30,
)
print(resp.status_code, resp.text)

# End the turn here. When the endpoint returns 200, the webhook fires once
# with the observed value, and the woken session continues the work.
