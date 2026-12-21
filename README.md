
BBsenai Risk Intelligence v2.8.0 (x402 v2 & MCP Server)

Real-time pre-trade circuit breaker, rumor/FUD detection, and bilingual Asia regulatory intelligence for automated trading agents, settled per request in USDC on Base Mainnet (eip155:8453) via the x402 v2 protocol.
• Live Portal: https://bbsenai.app
• Discovery Specs: /llms.txt, /skill.md, /.well-known/x402.json, /.well-known/mcp.json, /.well-known/agent.json, /openapi-x402.json
• Settlement: Base Mainnet Gasless EIP-3009 USDC (chainId: eip155:8453)

Setup & Usage

1. Install Python dependencies: mcp, httpx, eth-account, and x402.
2. Add your Base wallet key (EVM_PRIVATE_KEY) inside your MCP client configuration and launch mcp_server.py.
3. For detailed JSON schemas and live telemetry, visit BBsenai Risk.

Endpoints & Tools

- **Pre-Trade Circuit Breaker (`trade_gate`)** — **🎁 3 Free Trial Calls/Day** (zero wallet setup required for testing), then **$0.06 USDC/call** on Base Mainnet (`x402 v2`). Returns deterministic `ALLOW`, `REDUCE_50`, or `HALT` signals.

• Trade Gate ($0.06 USDC) — POST /v1/trade-gate returns a quick safety decision (ALLOW, REDUCE_50, or HALT) with safe leverage limits before opening trades.
• Risk Screen ($0.05 USDC) — POST /v1/screen audits social rumors and contract risks across crypto, ETFs, and tokenized shares.
• China & HK Pulse ($0.08 USDC) — POST /v1/china-hk-pulse checks Chinese and English regulatory notices from regional authorities.
• Weekly Brief & Batch ($0.20–$0.25 USDC) — POST /v1/batch-screen and GET /v1/hk-weekly-report deliver multi-asset audits and macro summaries.
• Free Previews (0.00 USDC) — Test sample feeds via GET /v1/live-radar, /v1/trade-gate-preview, /v1/screen-preview, and /v1/pulse-preview.

please visit bbsenai.app for more info
