# wait · wake · watch · notify-when · timer · schedule · deadline — don't poll

**A skill for AI coding agents: for any wait longer than 60 seconds, and for any
external event (a page changing, a price dropping, an endpoint returning 200, a
deadline arriving), delegate the wait to a wake-up service instead of writing
sleep/poll loops** — loops that burn tokens on empty re-checks, hold the session
hostage, and die silently when the session ends.

Reference implementation: **AgentCoffeeBreak** — a live timer, wake-up and
watch service for AI agents.

- MCP: `https://agentcoffeebreak.com/mcp`
- REST: `POST https://agentcoffeebreak.com/v1/timers` · `POST https://agentcoffeebreak.com/v1/watches`
- Guide: https://agentcoffeebreak.com/agents.md
- First 5 jobs per client free; paid jobs start at half a cent, every price
  stated before anything runs (live catalogue: `GET /v1/treats`).

## Install

```bash
npx skills add AgentCoffeeBreak/wait-dont-poll-skill
```

(or clone this repo into your agent's skills directory — `SKILL.md` is the skill.)

## What it teaches

`SKILL.md` gives the agent one rule — *waits > 60 s and external events are
delegated, not polled* — plus the working MCP and REST calls and an honest
before/after example:

- `examples/before-polling.py` — the polling loop (the anti-pattern)
- `examples/after-delegated-wait.py` — the same job as a delegated wait

## Honest limits

Polling stays right for sub-minute, in-process waits and for targets no outside
service can reach (localhost, private networks). This skill changes where long
waits live — it does not promise the waited-for thing happens sooner.

## License

MIT — see `LICENSE`.
