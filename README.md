# DefiLlama Protocols by TVL

A public, machine-readable snapshot of DeFi protocols tracked by [DefiLlama](https://defillama.com/protocols), sorted by total value locked (TVL). Only protocols with **at least $500,000 TVL** are included in the main dataset.

Data comes from DefiLlama's public API and is refreshed by a scheduled GitHub Action. It can also be refreshed locally with the script in `scripts/`.

## Current snapshot

<!-- STATS:START -->
- **Snapshot (UTC):** 2027-01-01 14:53:33
- **Source:** [DefiLlama `/protocols`](https://api.llama.fi/protocols) — 9,419 protocols listed
- **Included:** 1,342 protocols with TVL ≥ $500,000 (8,077 excluded, of which 3,773 have zero or missing TVL)
- **Combined TVL:** $382.46B (excluding `CEX` entries: $192.66B)
- **Median TVL of included protocols:** $5.39M
- **Coverage:** 61 categories, 340 chains
- **Protocols with 24h fees / revenue data:** 736 / 713 (blank means not reported, not zero)
<!-- STATS:END -->

## Top protocols by TVL

Top 25 of the included protocols. The full, sorted list is in [`data/protocols.csv`](data/protocols.csv).

<!-- TOP:START -->
| # | Protocol | Category | TVL | 1d % | 7d % | Chains |
|---:|---|---|---:|---:|---:|---:|
| 1 | [Binance CEX](https://defillama.com/protocol/binance-cex) | CEX | $99.96B | -1.38% | -0.60% | 46 |
| 2 | [OKX](https://defillama.com/protocol/okx) | CEX | $24.73B | -1.40% | -2.30% | 28 |
| 3 | [Lido Liquid Staking](https://defillama.com/protocol/lido-liquid-staking) | Liquid Staking | $15.47B | -2.13% | -0.48% | 5 |
| 4 | [Aave V3](https://defillama.com/protocol/aave-v3) | Lending | $12.78B | -1.15% | -2.76% | 21 |
| 5 | [Bybit](https://defillama.com/protocol/bybit) | CEX | $12.22B | -0.96% | -4.14% | 43 |
| 6 | [Robinhood](https://defillama.com/protocol/robinhood) | CEX | $10.39B | -2.32% | -0.38% | 9 |
| 7 | [Bitfinex](https://defillama.com/protocol/bitfinex) | CEX | $10.03B | -3.02% | -2.61% | 24 |
| 8 | [Morpho Blue](https://defillama.com/protocol/morpho-blue) | Lending | $8.93B | -0.33% | +0.40% | 46 |
| 9 | [SSV Network](https://defillama.com/protocol/ssv-network) | Staking Pool | $8.62B | -1.41% | -0.02% | 1 |
| 10 | [LayerZero V2](https://defillama.com/protocol/layerzero-v2) | Bridge | $6.92B | -0.74% | -3.31% | 91 |
| 11 | [Binance staked ETH](https://defillama.com/protocol/binance-staked-eth) | Liquid Staking | $6.32B | -0.83% | +1.68% | 2 |
| 12 | [WBTC](https://defillama.com/protocol/wbtc) | Bridge | $5.82B | -2.94% | -1.78% | 1 |
| 13 | [Hyperliquid Bridge](https://defillama.com/protocol/hyperliquid-bridge) | Bridge | $5.41B | -0.60% | -1.30% | 2 |
| 14 | [Coinbase Bridge](https://defillama.com/protocol/coinbase-bridge) | Bridge | $5.26B | -2.50% | -4.44% | 5 |
| 15 | [Ethena USDe](https://defillama.com/protocol/ethena-usde) | Basis Trading | $5.08B | -0.10% | +0.36% | 1 |
| 16 | [Gate](https://defillama.com/protocol/gate) | CEX | $4.66B | -0.88% | -3.48% | 176 |
| 17 | [Bitget](https://defillama.com/protocol/bitget) | CEX | $4.61B | -0.30% | -3.38% | 85 |
| 18 | [Sky Lending](https://defillama.com/protocol/sky-lending) | CDP | $4.60B | +4.26% | +4.90% | 1 |
| 19 | [EigenCloud](https://defillama.com/protocol/eigencloud) | Restaking | $3.38B | -1.67% | -0.29% | 1 |
| 20 | [Binance Bitcoin](https://defillama.com/protocol/binance-bitcoin) | Bridge | $3.37B | -3.00% | -1.83% | 1 |
| 21 | [Gemini](https://defillama.com/protocol/gemini) | CEX | $3.33B | -2.35% | +0.39% | 2 |
| 22 | [ether.fi Stake](https://defillama.com/protocol/ether.fi-stake) | Liquid Staking | $3.25B | -0.59% | +2.91% | 6 |
| 23 | [Bitstamp](https://defillama.com/protocol/bitstamp) | CEX | $3.14B | +3.15% | -2.29% | 25 |
| 24 | [SparkLend](https://defillama.com/protocol/sparklend) | Lending | $3.10B | +0.80% | +2.71% | 2 |
| 25 | [HTX](https://defillama.com/protocol/htx) | CEX | $3.08B | -0.09% | +0.03% | 19 |
<!-- TOP:END -->

## TVL by category

Top 20 categories. All categories are in [`data/categories.csv`](data/categories.csv).

<!-- CATEGORIES:START -->
| Category | Protocols | Total TVL | Share | Median TVL | Largest protocol |
|---|---:|---:|---:|---:|---|
| CEX | 64 | $189.80B | 49.63% | $55.27M | [Binance CEX](https://defillama.com/protocol/binance-cex) ($99.96B) |
| Lending | 131 | $39.86B | 10.42% | $5.52M | [Aave V3](https://defillama.com/protocol/aave-v3) ($12.78B) |
| Bridge | 69 | $39.10B | 10.22% | $18.73M | [LayerZero V2](https://defillama.com/protocol/layerzero-v2) ($6.92B) |
| Liquid Staking | 119 | $35.82B | 9.37% | $8.71M | [Lido Liquid Staking](https://defillama.com/protocol/lido-liquid-staking) ($15.47B) |
| Staking Pool | 13 | $10.31B | 2.70% | $16.21M | [SSV Network](https://defillama.com/protocol/ssv-network) ($8.62B) |
| Dexs | 269 | $9.51B | 2.49% | $2.33M | [Uniswap V3](https://defillama.com/protocol/uniswap-v3) ($1.15B) |
| Canonical Bridge | 50 | $9.22B | 2.41% | $14.46M | [Arbitrum Bridge](https://defillama.com/protocol/arbitrum-bridge) ($2.56B) |
| Risk Curators | 57 | $8.60B | 2.25% | $12.85M | [Sentora Curator](https://defillama.com/protocol/sentora-curator) ($2.71B) |
| Onchain Capital Allocator | 46 | $8.12B | 2.12% | $18.93M | [Spark Liquidity Layer](https://defillama.com/protocol/spark-liquidity-layer) ($1.39B) |
| Basis Trading | 27 | $7.66B | 2.00% | $26.27M | [Ethena USDe](https://defillama.com/protocol/ethena-usde) ($5.08B) |
| CDP | 37 | $6.00B | 1.57% | $2.76M | [Sky Lending](https://defillama.com/protocol/sky-lending) ($4.60B) |
| Restaking | 10 | $3.56B | 0.93% | $8.14M | [EigenCloud](https://defillama.com/protocol/eigencloud) ($3.38B) |
| Yield | 94 | $3.47B | 0.91% | $2.95M | [Spark Savings](https://defillama.com/protocol/spark-savings) ($1.58B) |
| RWA | 46 | $2.26B | 0.59% | $6.30M | [Huma](https://defillama.com/protocol/huma) ($418.73M) |
| Derivatives | 51 | $1.59B | 0.41% | $4.78M | [Jupiter Perpetual Exchange](https://defillama.com/protocol/jupiter-perpetual-exchange) ($559.74M) |
| Yield Aggregator | 39 | $942.75M | 0.25% | $4.28M | [CIAN Yield Layer](https://defillama.com/protocol/cian-yield-layer) ($287.17M) |
| Liquid Restaking | 12 | $591.27M | 0.15% | $9.18M | [Kelp](https://defillama.com/protocol/kelp) ($442.48M) |
| Privacy | 9 | $552.53M | 0.14% | $2.50M | [Tornado Cash](https://defillama.com/protocol/tornado-cash) ($367.39M) |
| Chain | 11 | $470.74M | 0.12% | $10.12M | [Fraxtal](https://defillama.com/protocol/fraxtal) ($164.70M) |
| CDP Manager | 2 | $460.96M | 0.12% | $230.48M | [Defi Saver Asset Management](https://defillama.com/protocol/defi-saver-asset-management) ($454.83M) |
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
