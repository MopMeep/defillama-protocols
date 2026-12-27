# DefiLlama Protocols by TVL

A public, machine-readable snapshot of DeFi protocols tracked by [DefiLlama](https://defillama.com/protocols), sorted by total value locked (TVL). Only protocols with **at least $500,000 TVL** are included in the main dataset.

Data comes from DefiLlama's public API and is refreshed by a scheduled GitHub Action. It can also be refreshed locally with the script in `scripts/`.

## Current snapshot

<!-- STATS:START -->
- **Snapshot (UTC):** 2026-12-27 13:07:23
- **Source:** [DefiLlama `/protocols`](https://api.llama.fi/protocols) — 9,359 protocols listed
- **Included:** 1,352 protocols with TVL ≥ $500,000 (8,007 excluded, of which 3,713 have zero or missing TVL)
- **Combined TVL:** $384.93B (excluding `CEX` entries: $193.14B)
- **Median TVL of included protocols:** $5.20M
- **Coverage:** 61 categories, 340 chains
- **Protocols with 24h fees / revenue data:** 737 / 714 (blank means not reported, not zero)
<!-- STATS:END -->

## Top protocols by TVL

Top 25 of the included protocols. The full, sorted list is in [`data/protocols.csv`](data/protocols.csv).

<!-- TOP:START -->
| # | Protocol | Category | TVL | 1d % | 7d % | Chains |
|---:|---|---|---:|---:|---:|---:|
| 1 | [Binance CEX](https://defillama.com/protocol/binance-cex) | CEX | $100.44B | +0.61% | +2.74% | 46 |
| 2 | [OKX](https://defillama.com/protocol/okx) | CEX | $25.17B | +0.46% | +1.79% | 28 |
| 3 | [Lido Liquid Staking](https://defillama.com/protocol/lido-liquid-staking) | Liquid Staking | $15.37B | +1.46% | +2.81% | 5 |
| 4 | [Aave V3](https://defillama.com/protocol/aave-v3) | Lending | $13.11B | +1.17% | +3.60% | 21 |
| 5 | [Bybit](https://defillama.com/protocol/bybit) | CEX | $12.73B | +0.59% | +1.91% | 43 |
| 6 | [Robinhood](https://defillama.com/protocol/robinhood) | CEX | $10.44B | +0.86% | +5.40% | 9 |
| 7 | [Bitfinex](https://defillama.com/protocol/bitfinex) | CEX | $9.97B | +0.53% | +4.57% | 24 |
| 8 | [Morpho Blue](https://defillama.com/protocol/morpho-blue) | Lending | $8.87B | +1.06% | +3.21% | 46 |
| 9 | [SSV Network](https://defillama.com/protocol/ssv-network) | Staking Pool | $8.55B | +1.87% | +3.72% | 1 |
| 10 | [LayerZero V2](https://defillama.com/protocol/layerzero-v2) | Bridge | $7.07B | -0.34% | +0.76% | 91 |
| 11 | [Binance staked ETH](https://defillama.com/protocol/binance-staked-eth) | Liquid Staking | $6.21B | +1.18% | +3.07% | 2 |
| 12 | [WBTC](https://defillama.com/protocol/wbtc) | Bridge | $5.88B | +1.11% | +7.60% | 1 |
| 13 | [Coinbase Bridge](https://defillama.com/protocol/coinbase-bridge) | Bridge | $5.53B | +1.34% | +201.64% | 5 |
| 14 | [Hyperliquid Bridge](https://defillama.com/protocol/hyperliquid-bridge) | Bridge | $5.45B | -0.53% | -0.41% | 2 |
| 15 | [Ethena USDe](https://defillama.com/protocol/ethena-usde) | Basis Trading | $5.07B | +0.03% | +5.45% | 1 |
| 16 | [Gate](https://defillama.com/protocol/gate) | CEX | $4.78B | +0.61% | -1.54% | 176 |
| 17 | [Bitget](https://defillama.com/protocol/bitget) | CEX | $4.73B | +0.51% | +0.11% | 85 |
| 18 | [Sky Lending](https://defillama.com/protocol/sky-lending) | CDP | $4.60B | +0.36% | +5.37% | 1 |
| 19 | [Binance Bitcoin](https://defillama.com/protocol/binance-bitcoin) | Bridge | $3.40B | +1.20% | +7.35% | 1 |
| 20 | [EigenCloud](https://defillama.com/protocol/eigencloud) | Restaking | $3.34B | +2.25% | +3.09% | 1 |
| 21 | [Gemini](https://defillama.com/protocol/gemini) | CEX | $3.33B | +1.54% | +11.04% | 2 |
| 22 | [Bitstamp](https://defillama.com/protocol/bitstamp) | CEX | $3.20B | +0.35% | +4.28% | 25 |
| 23 | [ether.fi Stake](https://defillama.com/protocol/ether.fi-stake) | Liquid Staking | $3.15B | +1.18% | +3.46% | 6 |
| 24 | [HTX](https://defillama.com/protocol/htx) | CEX | $3.09B | +0.65% | +2.79% | 19 |
| 25 | [SparkLend](https://defillama.com/protocol/sparklend) | Lending | $3.01B | +1.63% | +5.97% | 2 |
<!-- TOP:END -->

## TVL by category

Top 20 categories. All categories are in [`data/categories.csv`](data/categories.csv).

<!-- CATEGORIES:START -->
| Category | Protocols | Total TVL | Share | Median TVL | Largest protocol |
|---|---:|---:|---:|---:|---|
| CEX | 66 | $191.79B | 49.82% | $57.23M | [Binance CEX](https://defillama.com/protocol/binance-cex) ($100.44B) |
| Lending | 132 | $40.05B | 10.40% | $5.62M | [Aave V3](https://defillama.com/protocol/aave-v3) ($13.11B) |
| Bridge | 70 | $39.89B | 10.36% | $19.32M | [LayerZero V2](https://defillama.com/protocol/layerzero-v2) ($7.07B) |
| Liquid Staking | 120 | $35.49B | 9.22% | $9.43M | [Lido Liquid Staking](https://defillama.com/protocol/lido-liquid-staking) ($15.37B) |
| Staking Pool | 13 | $10.15B | 2.64% | $15.96M | [SSV Network](https://defillama.com/protocol/ssv-network) ($8.55B) |
| Dexs | 275 | $9.57B | 2.49% | $2.25M | [Uniswap V3](https://defillama.com/protocol/uniswap-v3) ($1.13B) |
| Canonical Bridge | 49 | $9.30B | 2.42% | $17.24M | [Arbitrum Bridge](https://defillama.com/protocol/arbitrum-bridge) ($2.57B) |
| Risk Curators | 57 | $8.58B | 2.23% | $12.96M | [Sentora Curator](https://defillama.com/protocol/sentora-curator) ($2.69B) |
| Onchain Capital Allocator | 46 | $7.83B | 2.03% | $19.18M | [Veda](https://defillama.com/protocol/veda) ($1.35B) |
| Basis Trading | 27 | $7.67B | 1.99% | $26.26M | [Ethena USDe](https://defillama.com/protocol/ethena-usde) ($5.07B) |
| CDP | 37 | $6.02B | 1.56% | $2.76M | [Sky Lending](https://defillama.com/protocol/sky-lending) ($4.60B) |
| Restaking | 10 | $3.53B | 0.92% | $6.76M | [EigenCloud](https://defillama.com/protocol/eigencloud) ($3.34B) |
| Yield | 94 | $3.48B | 0.90% | $3.00M | [Spark Savings](https://defillama.com/protocol/spark-savings) ($1.57B) |
| RWA | 45 | $2.26B | 0.59% | $6.06M | [Huma](https://defillama.com/protocol/huma) ($427.31M) |
| Derivatives | 52 | $1.60B | 0.42% | $4.49M | [Jupiter Perpetual Exchange](https://defillama.com/protocol/jupiter-perpetual-exchange) ($556.26M) |
| Yield Aggregator | 39 | $935.70M | 0.24% | $4.33M | [CIAN Yield Layer](https://defillama.com/protocol/cian-yield-layer) ($285.48M) |
| Liquid Restaking | 12 | $582.09M | 0.15% | $8.96M | [Kelp](https://defillama.com/protocol/kelp) ($434.69M) |
| Privacy | 9 | $551.28M | 0.14% | $2.05M | [Tornado Cash](https://defillama.com/protocol/tornado-cash) ($363.86M) |
| Chain | 11 | $476.78M | 0.12% | $10.62M | [Fraxtal](https://defillama.com/protocol/fraxtal) ($170.43M) |
| CDP Manager | 2 | $456.89M | 0.12% | $228.45M | [Defi Saver Asset Management](https://defillama.com/protocol/defi-saver-asset-management) ($450.83M) |
<!-- CATEGORIES:END -->

## Files

| File | Description |
|---|---|
| [`data/protocols.csv`](data/protocols.csv) | One row per protocol with TVL ≥ $500k, sorted by TVL (descending). Spreadsheet-friendly. |
| [`data/protocols.json`](data/protocols.json) | The same records with proper types, nested `chains`, and the raw per-chain `chain_tvls` breakdown. |
| [`data/categories.csv`](data/categories.csv) | Per-category aggregates: protocol count, total/median TVL, share of TVL, largest protocol. |
| [`data/snapshot.json`](data/snapshot.json) | Snapshot metadata: fetch time, source URLs, counts and totals. |
| [`scripts/refresh.py`](scripts/refresh.py) | Standard-library-only Python script that rebuilds all of the above (and the tables in this README). |
| [`.github/workflows/refresh.yml`](.github/workflows/refresh.yml) | Daily scheduled refresh that commits data changes. |

### `protocols.csv` columns

| Column | Notes |
|---|---|
| `rank` | 1 = highest TVL in the filtered dataset |
| `name`, `slug` | Protocol name and DefiLlama slug (`https://defillama.com/protocol/<slug>`) |
| `category` | DefiLlama category (e.g. `Lending`, `Liquid Staking`, `Dexs`, `CEX`) |
| `tvl_usd` | Total value locked in USD, as reported by DefiLlama |
| `change_1h_pct`, `change_1d_pct`, `change_7d_pct` | TVL change over 1 hour / 1 day / 7 days, in percent |
| `mcap_usd` | Market cap when DefiLlama has a token linked, otherwise blank |
| `chain_count`, `chains` | Number of chains and a comma-separated list of chains |
| `parent` | Parent protocol slug for child protocols (e.g. `aave` for `aave-v3`) |
| `url`, `twitter`, `description` | Project website, X/Twitter handle, short description |
| `symbol`, `gecko_id` | Token symbol and CoinGecko id when available |
| `audits` | Number of audits as counted by DefiLlama |
| `listed_at` | Date the protocol was listed on DefiLlama (UTC) |
| `defillama_url` | Protocol page on DefiLlama |
| `fees_*`, `revenue_*` | Fees and revenue (`24h`, `7d`, `30d`, `1y`, `annualized_1y`) from DefiLlama's fees endpoint; blank means not reported |

## Methodology & caveats

- **Source:** [`https://api.llama.fi/protocols`](https://api.llama.fi/protocols), DefiLlama's public API. Fees and revenue come from [`/overview/fees`](https://api.llama.fi/overview/fees) (`dataType=dailyFees` and `dataType=dailyRevenue`).
- **Why the API and not GitHub?** DefiLlama's GitHub contains the *adapter code* that computes TVL ([`DefiLlama/DefiLlama-Adapters`](https://github.com/DefiLlama/DefiLlama-Adapters)) and fees/revenue ([`DefiLlama/dimension-adapters`](https://github.com/DefiLlama/dimension-adapters)), not the computed numbers for each protocol. The latest aggregated values are served by the API.
- **Filter:** `tvl_usd >= 500000`. Protocols with zero/missing TVL or below the threshold are dropped. Run `python3 scripts/refresh.py --min-tvl 0` to get every protocol with a reported TVL.
- **Sorting:** descending by `tvl_usd`; ties are broken alphabetically.
- **CEX entries:** DefiLlama lists centralized exchanges (category `CEX`) alongside DeFi protocols. They are kept to mirror DefiLlama's listing; filter on `category != "CEX"` if you only want DeFi.
- **Fees/revenue:** matched to TVL protocols by slug, falling back to DefiLlama's protocol id. Coverage is partial; blank cells mean "not reported", not zero.
- **`chain_tvls` (JSON only):** raw per-chain breakdown from the API. Keys can include sub-categories such as `<Chain>-borrowed`, `<Chain>-staking`, `<Chain>-vesting`, `<Chain>-pool2` or `<Chain>-OwnTokens`, and the values do not always add up to `tvl_usd` for lending protocols. Treat `tvl_usd` as the canonical total.
- **Accuracy:** numbers are DefiLlama's estimates, not audited figures. DefiLlama flags some protocols as having misrepresented tokens; that flag is not included here — check the API directly if it matters for your use case.
- Values change continuously; always check `generated_at` in [`data/snapshot.json`](data/snapshot.json).

## Refreshing locally

Requires Python 3.10+ (no third-party packages):

```bash
python3 scripts/refresh.py                     # rebuild data/ and README tables (TVL >= $500k)
python3 scripts/refresh.py --min-tvl 1000000   # different threshold
python3 scripts/refresh.py --min-tvl 0         # include every protocol with a reported TVL
python3 scripts/refresh.py --skip-fees         # skip the fees/revenue requests
python3 scripts/refresh.py --help
```

The scheduled workflow runs the same command daily at 06:17 UTC and pushes a commit only when generated files changed. It can also be triggered manually from the Actions tab (`workflow_dispatch`).

## Attribution

Data is sourced from [DefiLlama](https://defillama.com) and belongs to its contributors; this repository only reorganizes their public API output.
