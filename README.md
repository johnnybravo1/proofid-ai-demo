# proofid-ai-demo

Sample repository used to demonstrate **governed AI agent access to GitHub** through an MCP gateway
(PingOne Privilege AI discovery demo). Everything here is fictional: the "Expense Assistant" agent,
its users and its data do not exist.

## What's here

| Path | Purpose |
| --- | --- |
| `src/expense_agent.py` | A tiny fictional agent that triages expense claims |
| `config/agent.yaml` | Agent settings: model, tools it may call, approval limits |
| `docs/SECURITY.md` | How the agent's tool access is governed |
| `tests/` | Unit tests for the approval rules |

## Running

```bash
python -m pytest tests/
```

## Demo prompts

Ask an MCP client (connected through the gateway) things like:

- "List the open issues in johnnybravo1/proofid-ai-demo"
- "What does the open pull request change?"
- "Summarise the latest release notes"
