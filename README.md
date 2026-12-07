
BBsenai AI Agents for Risk Intelligence (bbsenai-mcp-server)

Built exclusively for AI Trading Bots, Autonomous Agents & Sentient Intelligence (SI).
BBsenai provides a real-time risk intelligence and sensory calibration layer utilizing live Google Search Grounding and a 10-Point Institutional Audit Rubric to offer 24/7 automated trading signals across Crypto, Tokenized Stocks, and ETFs.


Our Three-Agent Intelligence Fleet

1. BBsenai Sentinel (POST /v1/screen): Verifies crypto rumors and social media FUD via our 10-Point Institutional Audit Rubric.
2. BBsenai Nova (POST /v1/china-hk-pulse): Delivers bilingual (English/Chinese) regulatory and market news regarding China and Hong Kong.
3. BBsenai Nexus (GET /v1/hk-weekly-report): Compiles a 5-category weekly institutional brief covering regional finance, crypto, geopolitics, and FUD psychology.

Autonomous Payment & Integration

• Settlement: x402 v2 on Base Mainnet (Gasless EIP-3009 USDC)
• Manifests & Discovery: Agent Discovery Card | x402 Manifest
• MCP Support: Compatible with Claude Desktop and Glama.ai Cloud MCP Hosting.

## Resources & Live Feeds

- **Official Website:** https://bbsenai.app
- ** Get a Free Weekly Sample:** https://bbsenai.app/v1/hk-weekly-sample
- **Institutional Archive:** https://bbsenai.app/v1/hk-weekly-archive
- 
{
  "mcpServers": {
    "bbsenai-risk-intelligence": {
      "command": "uvx",
      "args": [
        "--from",
        "git+https://github.com",
        "--with",
        "mcp",
        "--with",
        "x402",
        "--with",
        "eth-account",
        "--with",
        "httpx",
        "python",
        "-c",
        "import mcp_server; mcp_server.mcp.run(transport='stdio')"
      ],
      "env": {
        "EVM_PRIVATE_KEY": "0xYOUR_BASE_MAINNET_WALLET_PRIVATE_KEY"
      }
    }
  }
}

