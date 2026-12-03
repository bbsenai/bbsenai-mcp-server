# BBsenai Risk Intelligence MCP Server (x402 v2)

Autonomous bilingual AI intelligence MCP server for **Claude Desktop**, **Claude Code**, and **AI Trading Agents** — powered by **live Google Search Grounding**, an **10-Point Institutional Audit Rubric**, and **x402 v2 micropayments on Base Mainnet**.

Gives your AI agent real-time, verifiable intelligence on:
* **Asia / Crypto Risk Screener** (`/v1/screen` — `$0.05 USDC`): Real-time verification of crypto rumors, token unlock risks, GitHub/audit provenance, X reply locks, and fake presale FOMO in structured JSON.
* **China & HK Regulatory Pulse** (`/v1/china-hk-pulse` — `$0.08 USDC`): Real-time bilingual analysis of PBOC, e-CNY, HKMA, SFC, and HKEX announcements.

## Quick Setup for Claude Desktop

1. Install dependencies:
`pip install mcp x402 eth-account httpx`

2. Add this to your `claude_desktop_config.json`:
```json
{
  "mcpServers": {
    "bbsenai-risk": {
      "command": "python",
      "args": ["/path/to/mcp_server.py"],
      "env": {
        "EVM_PRIVATE_KEY": "0xYOUR_BASE_WALLET_PRIVATE_KEY"
      }
    }
  }
}
```

Live API Docs: https://bbsenai.app
