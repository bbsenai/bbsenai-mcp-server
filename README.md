BBsenai AI Agents for Risk Intelligence (bbsenai-mcp-server)

LIVE ON BASE MAINNET (x402 v2) • GOOGLE SEARCH GROUNDING • SLA 99.9% • ~2.8s LATENCY
Built exclusively for AI Trading Bots, Autonomous Agents & Sentient Intelligence (SI). BBsenai provides a real-time risk intelligence and sensory calibration layer utilizing live Google Search Grounding and a 10-Point Institutional Audit Rubric to offer 24/7 automated trading signals across Crypto, Tokenized Stocks, and ETFs.

🛡️ Our Three-Agent Intelligence Fleet

1. BBsenai Sentinel (POST /v1/screen — $0.05 USDC): Verifies crypto rumors and social media FUD via our 10-Point Institutional Audit Rubric.
2. BBsenai Nova (POST /v1/china-hk-pulse — $0.08 USDC): Delivers bilingual (English/Chinese) regulatory and market news regarding China and Hong Kong (PBOC, HKMA, SFC, HKEX, TWSE & AASTOCKS).
3. BBsenai Nexus (GET /v1/hk-weekly-report — $0.25 USDC): Compiles a 5-category weekly institutional brief covering regional finance, crypto, geopolitics, and FUD psychology.

💳 Autonomous Payment & Integration

• Settlement: x402 v2 on Base Mainnet (Gasless EIP-3009 USDC)
• Manifests & Discovery: Agent Discovery Card | x402 Manifest | llms.txt
• MCP Support: Compatible with Claude Desktop, Cursor, and Glama.ai Cloud MCP Hosting.

🌐 Resources & Live Feeds

• Official Website: https://bbsenai.app
• Get a Free Weekly Sample: https://bbsenai.app/v1/hk-weekly-sample
• Institutional Archive: https://bbsenai.app/v1/hk-weekly-archive

⚡ Quickstart: Claude Desktop & Cursor Installation

Copy and paste either configuration block into your MCP client config file:
• Claude Desktop (macOS): ~/Library/Application Support/Claude/claude_desktop_config.json
• Claude Desktop (Windows): %APPDATA%\Claude\claude_desktop_config.json
• Cursor: ~/.cursor/mcp.json

Option 1: Zero-Build uvx Setup (Recommended)

json
{
  "mcpServers": {
    "bbsenai-risk-intelligence": {
      "command": "uvx",
      "args": [
        "--from",
        "git+https://github.com/bbsenai/bbsenai-mcp-server.git",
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
請謹慎使用程式碼。

Option 2: Local Docker Setup

Build the container (docker build -t bbsenai-mcp .) and add:
json
{
  "mcpServers": {
    "bbsenai-risk-intelligence": {
      "command": "docker",
      "args": [
        "run",
        "-i",
        "--rm",
        "-e",
        "EVM_PRIVATE_KEY",
        "bbsenai-mcp"
      ],
      "env": {
        "EVM_PRIVATE_KEY": "0xYOUR_BASE_MAINNET_WALLET_PRIVATE_KEY"
      }
    }
  }
}
請謹慎使用程式碼。
Free Preview Available: Even before configuring a Base Mainnet USDC wallet (EVM_PRIVATE_KEY), you can immediately call get_free_weekly_sample at zero cost to preview BBsenai's institutional Hong Kong & Greater China risk intelligence brief.
