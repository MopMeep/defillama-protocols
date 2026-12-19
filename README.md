# DefiLlama Protocols by TVL

A public, machine-readable snapshot of DeFi protocols tracked by [DefiLlama](https://defillama.com/protocols), sorted by total value locked (TVL). Only protocols with **at least $500,000 TVL** are included in the main dataset.

Data comes from DefiLlama's public API and is refreshed by a scheduled GitHub Action. It can also be refreshed locally with the script in `scripts/`.

## Current snapshot

<!-- STATS:START -->
- **Snapshot (UTC):** 2026-12-19 11:57:22
- **Source:** [DefiLlama `/protocols`](https://api.llama.fi/protocols) — 9,304 protocols listed
- **Included:** 1,358 protocols with TVL ≥ $500,000 (7,946 excluded, of which 3,696 have zero or missing TVL)
- **Combined TVL:** $373.54B (excluding `CEX` entries: $185.05B)
- **Median TVL of included protocols:** $4.92M
- **Coverage:** 61 categories, 338 chains
- **Protocols with 24h fees / revenue data:** 733 / 711 (blank means not reported, not zero)
<!-- STATS:END -->

## Top protocols by TVL

Top 25 of the included protocols. The full, sorted list is in [`data/protocols.csv`](data/protocols.csv).

<!-- TOP:START -->
| # | Protocol | Category | TVL | 1d % | 7d % | Chains |
|---:|---|---|---:|---:|---:|---:|
| 1 | [Binance CEX](https://defillama.com/protocol/binance-cex) | CEX | $98.02B | +3.33% | +0.53% | 46 |
| 2 | [OKX](https://defillama.com/protocol/okx) | CEX | $24.96B | +3.92% | +1.14% | 28 |
| 3 | [Lido Liquid Staking](https://defillama.com/protocol/lido-liquid-staking) | Liquid Staking | $15.14B | +9.68% | +7.22% | 5 |
| 4 | [Aave V3](https://defillama.com/protocol/aave-v3) | Lending | $12.82B | +5.63% | +2.24% | 21 |
| 5 | [Bybit](https://defillama.com/protocol/bybit) | CEX | $12.62B | +3.14% | +0.45% | 42 |
| 6 | [Robinhood](https://defillama.com/protocol/robinhood) | CEX | $10.03B | +6.23% | +1.60% | 9 |
| 7 | [Bitfinex](https://defillama.com/protocol/bitfinex) | CEX | $9.66B | +2.93% | -3.42% | 24 |
| 8 | [Morpho Blue](https://defillama.com/protocol/morpho-blue) | Lending | $8.63B | +3.33% | +2.24% | 46 |
| 9 | [SSV Network](https://defillama.com/protocol/ssv-network) | Staking Pool | $8.25B | +10.99% | +11.53% | 1 |
| 10 | [LayerZero V2](https://defillama.com/protocol/layerzero-v2) | Bridge | $6.99B | +1.37% | +1.19% | 91 |
| 11 | [Binance staked ETH](https://defillama.com/protocol/binance-staked-eth) | Liquid Staking | $6.09B | +9.78% | +6.97% | 2 |
| 12 | [WBTC](https://defillama.com/protocol/wbtc) | Bridge | $5.54B | +5.07% | +40.28% | 1 |
| 13 | [Hyperliquid Bridge](https://defillama.com/protocol/hyperliquid-bridge) | Bridge | $5.50B | +1.69% | +0.86% | 2 |
| 14 | [Gate](https://defillama.com/protocol/gate) | CEX | $5.08B | +5.01% | +1.82% | 176 |
| 15 | [Bitget](https://defillama.com/protocol/bitget) | CEX | $5.01B | +2.66% | -0.54% | 85 |
| 16 | [Ethena USDe](https://defillama.com/protocol/ethena-usde) | Basis Trading | $4.76B | +0.66% | +1.09% | 1 |
| 17 | [Sky Lending](https://defillama.com/protocol/sky-lending) | CDP | $4.37B | +3.25% | +9.59% | 1 |
| 18 | [EigenCloud](https://defillama.com/protocol/eigencloud) | Restaking | $3.28B | +8.75% | +2.78% | 1 |
| 19 | [Binance Bitcoin](https://defillama.com/protocol/binance-bitcoin) | Bridge | $3.20B | +5.33% | -1.32% | 1 |
| 20 | [TENET](https://defillama.com/protocol/tenet) | Bridge | $3.18B | +0.01% | -5.55% | 1 |
| 21 | [Bitstamp](https://defillama.com/protocol/bitstamp) | CEX | $3.11B | +7.57% | +6.45% | 25 |
| 22 | [ether.fi Stake](https://defillama.com/protocol/ether.fi-stake) | Liquid Staking | $3.08B | +9.53% | +8.54% | 6 |
| 23 | [Gemini](https://defillama.com/protocol/gemini) | CEX | $3.06B | +5.55% | +0.34% | 2 |
| 24 | [HTX](https://defillama.com/protocol/htx) | CEX | $3.02B | +1.58% | +3.98% | 19 |
| 25 | [MEXC](https://defillama.com/protocol/mexc) | CEX | $2.99B | +1.77% | +0.80% | 25 |
<!-- TOP:END -->

## TVL by category

Top 20 categories. All categories are in [`data/categories.csv`](data/categories.csv).

<!-- CATEGORIES:START -->
| Category | Protocols | Total TVL | Share | Median TVL | Largest protocol |
|---|---:|---:|---:|---:|---|
| CEX | 66 | $188.49B | 50.46% | $56.17M | [Binance CEX](https://defillama.com/protocol/binance-cex) ($98.02B) |
| Lending | 131 | $39.47B | 10.57% | $5.76M | [Aave V3](https://defillama.com/protocol/aave-v3) ($12.82B) |
| Bridge | 72 | $35.56B | 9.52% | $18.16M | [LayerZero V2](https://defillama.com/protocol/layerzero-v2) ($6.99B) |
| Liquid Staking | 120 | $35.02B | 9.37% | $8.45M | [Lido Liquid Staking](https://defillama.com/protocol/lido-liquid-staking) ($15.14B) |
| Staking Pool | 14 | $9.71B | 2.60% | $14.92M | [SSV Network](https://defillama.com/protocol/ssv-network) ($8.25B) |
| Dexs | 278 | $9.56B | 2.56% | $2.26M | [Uniswap V3](https://defillama.com/protocol/uniswap-v3) ($1.11B) |
| Canonical Bridge | 50 | $9.55B | 2.56% | $16.01M | [Arbitrum Bridge](https://defillama.com/protocol/arbitrum-bridge) ($2.53B) |
| Risk Curators | 57 | $8.32B | 2.23% | $12.58M | [Sentora Curator](https://defillama.com/protocol/sentora-curator) ($2.61B) |
| Basis Trading | 27 | $7.22B | 1.93% | $26.54M | [Ethena USDe](https://defillama.com/protocol/ethena-usde) ($4.76B) |
| Onchain Capital Allocator | 43 | $6.65B | 1.78% | $20.29M | [Spark Liquidity Layer](https://defillama.com/protocol/spark-liquidity-layer) ($1.30B) |
| CDP | 36 | $5.76B | 1.54% | $2.77M | [Sky Lending](https://defillama.com/protocol/sky-lending) ($4.37B) |
| Restaking | 10 | $3.61B | 0.97% | $7.13M | [EigenCloud](https://defillama.com/protocol/eigencloud) ($3.28B) |
| Yield | 94 | $3.31B | 0.89% | $2.91M | [Spark Savings](https://defillama.com/protocol/spark-savings) ($1.42B) |
| RWA | 44 | $2.18B | 0.58% | $5.49M | [Huma](https://defillama.com/protocol/huma) ($379.49M) |
| Derivatives | 54 | $1.58B | 0.42% | $4.02M | [Jupiter Perpetual Exchange](https://defillama.com/protocol/jupiter-perpetual-exchange) ($544.53M) |
| Yield Aggregator | 39 | $910.15M | 0.24% | $5.02M | [CIAN Yield Layer](https://defillama.com/protocol/cian-yield-layer) ($264.14M) |
| Liquid Restaking | 13 | $585.23M | 0.16% | $8.76M | [Kelp](https://defillama.com/protocol/kelp) ($439.56M) |
| Privacy | 9 | $575.09M | 0.15% | $1.85M | [Tornado Cash](https://defillama.com/protocol/tornado-cash) ($400.42M) |
| Chain | 11 | $474.69M | 0.13% | $9.93M | [Fraxtal](https://defillama.com/protocol/fraxtal) ($166.04M) |
| CDP Manager | 2 | $440.50M | 0.12% | $220.25M | [Defi Saver Asset Management](https://defillama.com/protocol/defi-saver-asset-management) ($434.58M) |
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
