# DefiLlama Protocols by TVL

A public, machine-readable snapshot of DeFi protocols tracked by [DefiLlama](https://defillama.com/protocols), sorted by total value locked (TVL). Only protocols with **at least $500,000 TVL** are included in the main dataset.

Data comes from DefiLlama's public API and is refreshed by a scheduled GitHub Action. It can also be refreshed locally with the script in `scripts/`.

## Current snapshot

<!-- STATS:START -->
- **Snapshot (UTC):** 2026-12-31 14:26:10
- **Source:** [DefiLlama `/protocols`](https://api.llama.fi/protocols) — 9,412 protocols listed
- **Included:** 1,341 protocols with TVL ≥ $500,000 (8,071 excluded, of which 3,760 have zero or missing TVL)
- **Combined TVL:** $387.20B (excluding `CEX` entries: $194.67B)
- **Median TVL of included protocols:** $5.44M
- **Coverage:** 61 categories, 340 chains
- **Protocols with 24h fees / revenue data:** 735 / 712 (blank means not reported, not zero)
<!-- STATS:END -->

## Top protocols by TVL

Top 25 of the included protocols. The full, sorted list is in [`data/protocols.csv`](data/protocols.csv).

<!-- TOP:START -->
| # | Protocol | Category | TVL | 1d % | 7d % | Chains |
|---:|---|---|---:|---:|---:|---:|
| 1 | [Binance CEX](https://defillama.com/protocol/binance-cex) | CEX | $101.30B | +2.08% | +1.91% | 46 |
| 2 | [OKX](https://defillama.com/protocol/okx) | CEX | $25.08B | +1.59% | +0.24% | 28 |
| 3 | [Lido Liquid Staking](https://defillama.com/protocol/lido-liquid-staking) | Liquid Staking | $15.79B | +3.90% | +4.32% | 5 |
| 4 | [Aave V3](https://defillama.com/protocol/aave-v3) | Lending | $13.50B | +4.85% | +5.55% | 21 |
| 5 | [Bybit](https://defillama.com/protocol/bybit) | CEX | $12.33B | -1.11% | -2.76% | 43 |
| 6 | [Robinhood](https://defillama.com/protocol/robinhood) | CEX | $10.64B | +4.03% | +3.83% | 9 |
| 7 | [Bitfinex](https://defillama.com/protocol/bitfinex) | CEX | $10.34B | +5.31% | +3.84% | 24 |
| 8 | [Morpho Blue](https://defillama.com/protocol/morpho-blue) | Lending | $9.01B | +2.37% | +3.26% | 46 |
| 9 | [SSV Network](https://defillama.com/protocol/ssv-network) | Staking Pool | $8.74B | +4.26% | +4.64% | 1 |
| 10 | [LayerZero V2](https://defillama.com/protocol/layerzero-v2) | Bridge | $6.98B | +0.22% | -2.32% | 91 |
| 11 | [Binance staked ETH](https://defillama.com/protocol/binance-staked-eth) | Liquid Staking | $6.37B | +3.65% | +4.12% | 2 |
| 12 | [WBTC](https://defillama.com/protocol/wbtc) | Bridge | $5.98B | +4.39% | +4.53% | 1 |
| 13 | [Hyperliquid Bridge](https://defillama.com/protocol/hyperliquid-bridge) | Bridge | $5.44B | +0.28% | -0.32% | 2 |
| 14 | [Coinbase Bridge](https://defillama.com/protocol/coinbase-bridge) | Bridge | $5.39B | +2.19% | -1.40% | 5 |
| 15 | [Ethena USDe](https://defillama.com/protocol/ethena-usde) | Basis Trading | $5.08B | -0.01% | +0.53% | 1 |
| 16 | [Gate](https://defillama.com/protocol/gate) | CEX | $4.71B | +2.27% | -0.55% | 176 |
| 17 | [Bitget](https://defillama.com/protocol/bitget) | CEX | $4.63B | +0.47% | -1.56% | 85 |
| 18 | [Sky Lending](https://defillama.com/protocol/sky-lending) | CDP | $4.41B | -0.12% | +0.89% | 1 |
| 19 | [Binance Bitcoin](https://defillama.com/protocol/binance-bitcoin) | Bridge | $3.46B | +4.43% | +5.21% | 1 |
| 20 | [EigenCloud](https://defillama.com/protocol/eigencloud) | Restaking | $3.43B | +3.16% | +3.99% | 1 |
| 21 | [Gemini](https://defillama.com/protocol/gemini) | CEX | $3.40B | +4.29% | +5.78% | 2 |
| 22 | [ether.fi Stake](https://defillama.com/protocol/ether.fi-stake) | Liquid Staking | $3.26B | +3.72% | +5.05% | 6 |
| 23 | [HTX](https://defillama.com/protocol/htx) | CEX | $3.08B | +0.64% | +0.79% | 19 |
| 24 | [SparkLend](https://defillama.com/protocol/sparklend) | Lending | $3.08B | +3.70% | +5.34% | 2 |
| 25 | [Bitstamp](https://defillama.com/protocol/bitstamp) | CEX | $3.04B | -0.33% | -0.97% | 25 |
<!-- TOP:END -->

## TVL by category

Top 20 categories. All categories are in [`data/categories.csv`](data/categories.csv).

<!-- CATEGORIES:START -->
| Category | Protocols | Total TVL | Share | Median TVL | Largest protocol |
|---|---:|---:|---:|---:|---|
| CEX | 64 | $192.53B | 49.72% | $65.19M | [Binance CEX](https://defillama.com/protocol/binance-cex) ($101.30B) |
| Lending | 130 | $40.44B | 10.44% | $5.56M | [Aave V3](https://defillama.com/protocol/aave-v3) ($13.50B) |
| Bridge | 68 | $39.75B | 10.26% | $19.56M | [LayerZero V2](https://defillama.com/protocol/layerzero-v2) ($6.98B) |
| Liquid Staking | 120 | $36.32B | 9.38% | $8.46M | [Lido Liquid Staking](https://defillama.com/protocol/lido-liquid-staking) ($15.79B) |
| Staking Pool | 13 | $10.41B | 2.69% | $16.61M | [SSV Network](https://defillama.com/protocol/ssv-network) ($8.74B) |
| Dexs | 269 | $9.44B | 2.44% | $2.35M | [Uniswap V3](https://defillama.com/protocol/uniswap-v3) ($1.17B) |
| Canonical Bridge | 49 | $9.33B | 2.41% | $14.57M | [Arbitrum Bridge](https://defillama.com/protocol/arbitrum-bridge) ($2.60B) |
| Risk Curators | 57 | $8.61B | 2.22% | $12.93M | [Sentora Curator](https://defillama.com/protocol/sentora-curator) ($2.72B) |
| Onchain Capital Allocator | 46 | $8.07B | 2.08% | $18.98M | [Veda](https://defillama.com/protocol/veda) ($1.38B) |
| Basis Trading | 27 | $7.67B | 1.98% | $26.28M | [Ethena USDe](https://defillama.com/protocol/ethena-usde) ($5.08B) |
| CDP | 37 | $5.84B | 1.51% | $2.76M | [Sky Lending](https://defillama.com/protocol/sky-lending) ($4.41B) |
| Restaking | 10 | $3.62B | 0.94% | $8.12M | [EigenCloud](https://defillama.com/protocol/eigencloud) ($3.43B) |
| Yield | 94 | $3.48B | 0.90% | $3.01M | [Spark Savings](https://defillama.com/protocol/spark-savings) ($1.58B) |
| RWA | 46 | $2.27B | 0.58% | $6.38M | [Huma](https://defillama.com/protocol/huma) ($419.26M) |
| Derivatives | 51 | $1.59B | 0.41% | $4.88M | [Jupiter Perpetual Exchange](https://defillama.com/protocol/jupiter-perpetual-exchange) ($560.11M) |
| Yield Aggregator | 39 | $934.48M | 0.24% | $4.36M | [CIAN Yield Layer](https://defillama.com/protocol/cian-yield-layer) ($289.73M) |
| Liquid Restaking | 12 | $599.44M | 0.15% | $9.21M | [Kelp](https://defillama.com/protocol/kelp) ($448.06M) |
| Privacy | 9 | $560.14M | 0.14% | $2.53M | [Tornado Cash](https://defillama.com/protocol/tornado-cash) ($372.48M) |
| Chain | 11 | $476.93M | 0.12% | $10.38M | [Fraxtal](https://defillama.com/protocol/fraxtal) ($164.61M) |
| CDP Manager | 2 | $468.50M | 0.12% | $234.25M | [Defi Saver Asset Management](https://defillama.com/protocol/defi-saver-asset-management) ($462.27M) |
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
