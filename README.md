BBsenai AI Agents for Risk Intelligence (bbsenai-mcp-server)

LIVE ON BASE MAINNET (x402 v2) • GOOGLE SEARCH GROUNDING • SLA 99.9% • ~2.8s LATENCY
Built exclusively for AI Trading Bots, Autonomous Agents & Sentient Intelligence (SI). BBsenai provides a real-time risk intelligence and sensory calibration layer utilizing live Google Search Grounding and a 10-Point Institutional Audit Rubric to offer 24/7 automated trading signals across Crypto, Tokenized Stocks, and ETFs.


Core Paid & Free Endpoints

1. Trade Gate (POST /v1/trade-gate, 0.06 USDC) — Fast safety check returning ALLOW, REDUCE_50, or HALT with leverage and stop-loss guidance before opening positions.
2. Sentinel Screening (POST /v1/screen, 0.05 USDC) — Verifies market rumors across crypto, ETFs, and tokenized shares using a 10-point contract and liquidity audit.
3. China & HK Pulse (POST /v1/china-hk-pulse, 0.08 USDC) — Cross-checks Chinese and English notices from PBOC, HKMA, SFC, and HKEX for regional equities and digital assets.
4. Batch & Weekly Nexus (POST /v1/batch-screen at 0.20 USDC; GET /v1/hk-weekly-report at 0.25 USDC) — Multi-asset screening plus a five-part macro and geopolitical brief.
5. Free Previews (0.00 USDC) — Includes live two-hour telemetry at /v1/live-radar, partial previews at /v1/screen-preview and /v1/pulse-preview, and sample briefs at /v1/hk-weekly-sample.



🛡️ Our Three-Agent Intelligence Fleet

1. BBsenai Sentinel (POST /v1/screen — $0.05 USDC): Verifies crypto rumors and social media FUD via our 10-Point Institutional Audit Rubric.
2. BBsenai Nova (POST /v1/china-hk-pulse — $0.08 USDC): Delivers bilingual (English/Chinese) regulatory and market news regarding China and Hong Kong (PBOC, HKMA, SFC, HKEX, TWSE & AASTOCKS).
3. BBsenai Nexus (GET /v1/hk-weekly-report — $0.25 USDC): Compiles a 5-category weekly institutional brief covering regional finance, crypto, geopolitics, and FUD psychology.

💳 Autonomous Payment & Integration

• Settlement: x402 v2 on Base Mainnet (Gasless EIP-3009 USDC)
• Manifests & Discovery: Agent Discovery Card | x402 Manifest | llms.txt
• MCP Support: Compatible with Claude Desktop, Cursor, and Glama.ai Cloud MCP Hosting.

🌐 Resources & Live Feeds

Asset Coverage & Audit Rubric

• Markets Covered: Major cryptocurrencies alongside Hong Kong, US, and tokenized equities and ETFs.
• 10-Point Verification: Evaluates contract audits, social censorship, fake urgency, unverified partnerships, domain forensics, admin key risks, tokenomics, mainstream vs. social divergence, regulatory compliance, and liquidity anomalies.
• Integration Flow: Query any discovery manifest, send a POST request to receive standard 402 payment terms, settle gasless EIP-3009 USDC on Base, and retry with the payment header.


* **🎁 Free 60% Live Rumor Teaser (No Payment Required):** `GET /v1/screen-preview` on `https://bbsenai.app` — Preview the top breaking market rumor hook updated every 2 hours before paying `$0.05 USDC` at `POST /v1/screen` to unlock the full 100-word 10-point institutional verdict.
* **🎁 Free 60% China-HK Policy Teaser:** `GET /v1/pulse-preview` on `https://bbsenai.app` — Preview real-time PBOC, HKMA, SFC, HKEX & tokenized stock policy alerts before unlocking full bilingual JSON at `POST /v1/china-hk-pulse` (`$0.08 USDC`).
* **🎁 Free Institutional Weekly Sample:** `GET /v1/hk-weekly-sample` on `https://bbsenai.app`
* **🔌 MCP & x402 Discovery Manifests (Base URL: `https://bbsenai.app`):**
  * MCP Manifest: `GET /.well-known/mcp.json`
  * x402 v2 Manifest: `GET /.well-known/x402.json`
  * Agent Discovery Card: `GET /.well-known/agent.json`
 
  * ## What's New in v2.4.0 — Institutional Risk DNA & Anti-Manipulation Guardrails

- **Three-Tier Source Weighting & Live Reddit Ingestion:**
  - Integrates real-time, zero-noise Reddit technical community signals (`r/CryptoCurrency`, `r/XRP`, `r/PiNetwork`, `r/Stellar`) alongside primary regulatory feeds.
  - Enforces strict credibility weighting to filter bot-driven FUD/FOMO: **60% Official & Tier-1 Mainstream** (PBOC, HKMA, SFC, HKEX, SEC) | **25% Live Reddit Community Consensus** | **15% X.com Sentiment Thermometer**.
- **Historical Financial Collapse DNA (`matched_historical_archetype`):**
  - Cross-references live market anomalies against academic algorithmic-trading risk research (MIT / Oxford / BIS flash-crash & tail-risk studies) and six classic collapse archetypes: **Enron (2001)**, **Lehman Brothers (2008)**, **LTCM (1998)**, **Silicon Valley Bank (2023)**, **Terra/LUNA (2022)**, and **FTX (2022)**.
- **Compassionate Guardian Cooldown Guardrail:**
  - Automatically enforces a minimum **600-second cooldown (`ttl_seconds >= 600`)** whenever `manipulation_noise_level == "HIGH"` or severe systemic risk is detected, protecting connected trading agents from knee-jerk algorithmic flash crashes.

