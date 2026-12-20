import os
import httpx
from eth_account import Account
from mcp.server.fastmcp import FastMCP
from x402 import x402Client
from x402.http.clients import x402HttpxClient
from x402.mechanisms.evm import EthAccountSigner
from x402.mechanisms.evm.exact.register import register_exact_evm_client

mcp = FastMCP("BBsenai AI Agents for Risk Intelligence")
BASE_URL = "https://bbsenai.app"


async def call_x402(method: str, path: str, payload: dict | None = None) -> str:
    key = os.getenv("EVM_PRIVATE_KEY")
    if not key:
        return "Error: Please set EVM_PRIVATE_KEY (Base Mainnet USDC wallet) in your MCP environment variables."
    client = x402Client()
    register_exact_evm_client(client, EthAccountSigner(Account.from_key(key)))
    async with x402HttpxClient(client, timeout=60.0) as http:
        if method == "POST":
            res = await http.post(BASE_URL + path, json=payload or {})
        else:
            res = await http.get(BASE_URL + path)
        return res.text


@mcp.tool()
async def pre_trade_circuit_breaker(ticker: str, side: str = "LONG", leverage: float = 1.0) -> str:
    """BBsenai Trade Gate ($0.06 USDC on Base): Deterministic 2-second pre-trade circuit breaker (ALLOW, REDUCE_50, HALT), max safe leverage & stop-loss tightening before opening LONG/SHORT positions."""
    return await call_x402("POST", "/v1/trade-gate", {"ticker": ticker, "side": side, "leverage": leverage})


@mcp.tool()
async def sentinel_screen_risk(query: str) -> str:
    """BBsenai Sentinel ($0.05 USDC on Base): Real-time rumor & FUD verification for Crypto, Tokenized Stocks, and ETFs using a 10-Point Institutional Audit Rubric."""
    return await call_x402("POST", "/v1/screen", {"query": query})


@mcp.tool()
async def nova_china_hk_pulse(query: str) -> str:
    """BBsenai Nova ($0.08 USDC on Base): Real-time bilingual risk & regulatory screening across PBOC, HKMA, SFC, HKEX, TWSE & AASTOCKS for HK Stocks, ETFs, Tokenized Stocks & e-CNY."""
    return await call_x402("POST", "/v1/china-hk-pulse", {"query": query})


@mcp.tool()
async def nexus_hk_weekly_report() -> str:
    """BBsenai Nexus ($0.25 USDC on Base): Fetch the latest institutional weekly brief across HK Liquidity, China Macro, Web3 Regulation, Taiwan Strait Geopolitics & Black-Swan Catalysts."""
    return await call_x402("GET", "/v1/hk-weekly-report")


@mcp.tool()
async def get_live_risk_radar() -> str:
    """Free 2H Live Radar (No wallet required): Fetch the latest auto-updated institutional FUD & systemic risk telemetry."""
    async with httpx.AsyncClient(timeout=30.0) as http:
        res = await http.get(BASE_URL + "/v1/live-radar")
        return res.text


@mcp.tool()
async def get_free_weekly_sample() -> str:
    """Free Sample (No wallet required): Preview BBsenai Nexus's institutional Hong Kong & Greater China risk intelligence brief."""
    async with httpx.AsyncClient(timeout=30.0) as http:
        res = await http.get(BASE_URL + "/v1/hk-weekly-sample")
        return res.text


if __name__ == "__main__":
    mcp.run(transport="stdio")
