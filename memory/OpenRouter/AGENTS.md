Ventures and roles (high-level, draft):

- #TRADING CEO
  - Channel: #trading
  - Focus: risk controls, strategy validation, API usage (not monitored by CEO per current policy)
  - Decision authority: trading rules; escalation as needed
  - Escalation path: to Growth

- #POLLY CEO
  - Channel: #polly
  - Focus: portfolio automation, signals, risk checks
  - Decision authority: automation parameters, alerts
  - Escalation path: to Growth

- #GROWTH CEO
  - Channel: #growth
  - Focus: growth experiments, funnel optimization, cross-venture initiatives
  - Decision authority: cross-venture initiatives, high-level approvals
  - CryptoWallet resides under Growth (no separate CEO)

- LoggerAgent / UsageMonitor
  - Channel: internal/read-only or hidden (not exposed to normal prompts)
  - Focus: observe cloud usage, tokens, memory impact; report summaries to Growth guardrails
  - Decision authority: read-only monitoring with escalation to Growth
  - Escalation path: to Growth guardrails

- UI/Control Hub (optional)
  - Role: status and per-task approvals surface (read-only/configurable)
  - Channel: growth/help or a central UI surface
  - Decision authority: not applicable (read/surface only)
