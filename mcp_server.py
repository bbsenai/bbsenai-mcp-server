import os
from eth_account import Account
from mcp.server.fastmcp import FastMCP
from x402 import x402Client
from x402.http.clients import x402HttpxClient
from x402.mechanisms.evm import EthAccountSigner
from x402.mechanisms.evm.exact.register import register_exact_evm_client

mcp = FastMCP("BBsenai Risk Intelligence")
BASE_URL = "https://bbsenai.app"

async def call_x402(path: str, query: str) -> str:
    key = os.getenv("EVM_PRIVATE_KEY")
    if not key:
        return "Error: Please set EVM_PRIVATE_KEY (Base USDC wallet) in env."
    client = x402Client()
    register_exact_evm_client(client, EthAccountSigner(Account.from_key(key)))
    async with x402HttpxClient(client, timeout=60.0) as http:
        res = await http.post(BASE_URL + path, json={"query": query})
        return res.text

@mcp.tool()
async def screen_crypto_risk(query: str) -> str:
    """Verify crypto rumors, token unlock risks, and Asia news ($0.05 USDC on Base)."""
    return await call_x402("/v1/screen", query)

@mcp.tool()
async def china_hk_regulatory_pulse(query: str) -> str:
    """Analyze China (PBOC, e-CNY) & HK (HKMA, SFC, HKEX) macro/regulatory signals ($0.08 USDC on Base)."""
    return await call_x402("/v1/china-hk-pulse", query)

if __name__ == "__main__":
    mcp.run(transport="stdio")
