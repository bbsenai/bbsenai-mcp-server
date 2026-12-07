export const bbsenaiPlugin = {
  name: "@bbsenai/plugin-elizaos",
  description: "BBsenai Risk Intelligence (Sentinel & Nova) via x402 v2 Base Mainnet USDC",
  actions: [
    {
      name: "BBSENAI_SCREEN_RISK",
      similes: ["CHECK_FUD", "AUDIT_TOKEN_RISK", "VERIFY_CRYPTO_RUMOR", "BBSENAI_SENTINEL"],
      description: "Calls https://bbsenai.app/v1/screen ($0.05 USDC via x402) for 10-point risk & FUD audit.",
      validate: async () => true,
      handler: async (runtime, message, state, options, callback) => {
        const query = message?.content?.text || "";
        const fetchWithPay = runtime.getService("x402")?.fetch || fetch;
        const res = await fetchWithPay("https://bbsenai.app/v1/screen", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ query })
        });
        const data = await res.json();
        if (callback) await callback({ text: JSON.stringify(data, null, 2) });
        return data;
      }
    },
    {
      name: "BBSENAI_CHINA_HK_PULSE",
      similes: ["CHECK_HK_STOCKS", "CHINA_HK_REGULATION", "BOJ_MACRO_PULSE", "BBSENAI_NOVA"],
      description: "Calls https://bbsenai.app/v1/china-hk-pulse ($0.08 USDC via x402) for bilingual China/HK/Asia regulatory screening.",
      validate: async () => true,
      handler: async (runtime, message, state, options, callback) => {
        const query = message?.content?.text || "";
        const fetchWithPay = runtime.getService("x402")?.fetch || fetch;
        const res = await fetchWithPay("https://bbsenai.app/v1/china-hk-pulse", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ query })
        });
        const data = await res.json();
        if (callback) await callback({ text: JSON.stringify(data, null, 2) });
        return data;
      }
    }
  ]
};

export default bbsenaiPlugin;
