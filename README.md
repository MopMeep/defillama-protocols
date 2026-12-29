# DefiLlama Protocols by TVL

A public, machine-readable snapshot of DeFi protocols tracked by [DefiLlama](https://defillama.com/protocols), sorted by total value locked (TVL). Only protocols with **at least $500,000 TVL** are included in the main dataset.

Data comes from DefiLlama's public API and is refreshed by a scheduled GitHub Action. It can also be refreshed locally with the script in `scripts/`.

## Current snapshot

<!-- STATS:START -->
- **Snapshot (UTC):** 2026-12-29 14:56:46
- **Source:** [DefiLlama `/protocols`](https://api.llama.fi/protocols) — 9,385 protocols listed
- **Included:** 1,346 protocols with TVL ≥ $500,000 (8,039 excluded, of which 3,732 have zero or missing TVL)
- **Combined TVL:** $376.76B (excluding `CEX` entries: $189.27B)
- **Median TVL of included protocols:** $5.25M
- **Coverage:** 61 categories, 343 chains
- **Protocols with 24h fees / revenue data:** 736 / 713 (blank means not reported, not zero)
<!-- STATS:END -->

## Top protocols by TVL

Top 25 of the included protocols. The full, sorted list is in [`data/protocols.csv`](data/protocols.csv).

<!-- TOP:START -->
| # | Protocol | Category | TVL | 1d % | 7d % | Chains |
|---:|---|---|---:|---:|---:|---:|
| 1 | [Binance CEX](https://defillama.com/protocol/binance-cex) | CEX | $98.40B | +0.18% | +2.63% | 46 |
| 2 | [OKX](https://defillama.com/protocol/okx) | CEX | $24.54B | -0.89% | +1.08% | 28 |
| 3 | [Lido Liquid Staking](https://defillama.com/protocol/lido-liquid-staking) | Liquid Staking | $14.90B | +0.86% | +5.10% | 5 |
| 4 | [Aave V3](https://defillama.com/protocol/aave-v3) | Lending | $12.72B | -0.69% | +5.17% | 21 |
| 5 | [Bybit](https://defillama.com/protocol/bybit) | CEX | $12.44B | +0.15% | +1.60% | 43 |
| 6 | [Robinhood](https://defillama.com/protocol/robinhood) | CEX | $10.12B | -0.66% | +6.07% | 9 |
| 7 | [Bitfinex](https://defillama.com/protocol/bitfinex) | CEX | $9.81B | +0.32% | +3.83% | 24 |
| 8 | [Morpho Blue](https://defillama.com/protocol/morpho-blue) | Lending | $8.73B | +0.10% | +3.88% | 46 |
| 9 | [SSV Network](https://defillama.com/protocol/ssv-network) | Staking Pool | $8.30B | +1.24% | +7.02% | 1 |
| 10 | [LayerZero V2](https://defillama.com/protocol/layerzero-v2) | Bridge | $6.94B | -0.41% | -1.06% | 91 |
| 11 | [Binance staked ETH](https://defillama.com/protocol/binance-staked-eth) | Liquid Staking | $6.02B | +0.21% | +5.72% | 2 |
| 12 | [WBTC](https://defillama.com/protocol/wbtc) | Bridge | $5.67B | -1.39% | +6.69% | 1 |
| 13 | [Hyperliquid Bridge](https://defillama.com/protocol/hyperliquid-bridge) | Bridge | $5.43B | -0.18% | -0.03% | 2 |
| 14 | [Coinbase Bridge](https://defillama.com/protocol/coinbase-bridge) | Bridge | $5.25B | -2.74% | +195.37% | 5 |
| 15 | [Ethena USDe](https://defillama.com/protocol/ethena-usde) | Basis Trading | $5.08B | +0.21% | +2.15% | 1 |
| 16 | [Gate](https://defillama.com/protocol/gate) | CEX | $4.61B | +0.32% | +0.45% | 176 |
| 17 | [Bitget](https://defillama.com/protocol/bitget) | CEX | $4.58B | -0.83% | +1.93% | 85 |
| 18 | [Sky Lending](https://defillama.com/protocol/sky-lending) | CDP | $4.54B | -0.67% | +5.77% | 1 |
| 19 | [Binance Bitcoin](https://defillama.com/protocol/binance-bitcoin) | Bridge | $3.29B | -0.20% | +6.26% | 1 |
| 20 | [EigenCloud](https://defillama.com/protocol/eigencloud) | Restaking | $3.24B | +0.28% | +5.54% | 1 |
| 21 | [Gemini](https://defillama.com/protocol/gemini) | CEX | $3.24B | -0.83% | +7.91% | 2 |
| 22 | [ether.fi Stake](https://defillama.com/protocol/ether.fi-stake) | Liquid Staking | $3.09B | +1.93% | +6.68% | 6 |
| 23 | [HTX](https://defillama.com/protocol/htx) | CEX | $3.06B | +0.85% | +3.19% | 19 |
| 24 | [Bitstamp](https://defillama.com/protocol/bitstamp) | CEX | $3.01B | -1.41% | +2.04% | 25 |
| 25 | [SparkLend](https://defillama.com/protocol/sparklend) | Lending | $2.90B | -0.36% | +5.42% | 2 |
<!-- TOP:END -->

## TVL by category

Top 20 categories. All categories are in [`data/categories.csv`](data/categories.csv).

<!-- CATEGORIES:START -->
| Category | Protocols | Total TVL | Share | Median TVL | Largest protocol |
|---|---:|---:|---:|---:|---|
| CEX | 65 | $187.50B | 49.77% | $68.28M | [Binance CEX](https://defillama.com/protocol/binance-cex) ($98.40B) |
| Lending | 131 | $39.05B | 10.36% | $5.64M | [Aave V3](https://defillama.com/protocol/aave-v3) ($12.72B) |
| Bridge | 70 | $38.89B | 10.32% | $19.09M | [LayerZero V2](https://defillama.com/protocol/layerzero-v2) ($6.94B) |
| Liquid Staking | 118 | $34.55B | 9.17% | $8.83M | [Lido Liquid Staking](https://defillama.com/protocol/lido-liquid-staking) ($14.90B) |
| Staking Pool | 13 | $9.86B | 2.62% | $15.83M | [SSV Network](https://defillama.com/protocol/ssv-network) ($8.30B) |
| Dexs | 274 | $9.48B | 2.52% | $2.23M | [Uniswap V3](https://defillama.com/protocol/uniswap-v3) ($1.13B) |
| Canonical Bridge | 49 | $9.21B | 2.45% | $16.88M | [Arbitrum Bridge](https://defillama.com/protocol/arbitrum-bridge) ($2.49B) |
| Risk Curators | 57 | $8.55B | 2.27% | $12.86M | [Sentora Curator](https://defillama.com/protocol/sentora-curator) ($2.68B) |
| Onchain Capital Allocator | 46 | $7.73B | 2.05% | $18.89M | [Veda](https://defillama.com/protocol/veda) ($1.33B) |
| Basis Trading | 27 | $7.65B | 2.03% | $26.23M | [Ethena USDe](https://defillama.com/protocol/ethena-usde) ($5.08B) |
| CDP | 37 | $5.94B | 1.58% | $2.64M | [Sky Lending](https://defillama.com/protocol/sky-lending) ($4.54B) |
| Yield | 94 | $3.47B | 0.92% | $2.92M | [Spark Savings](https://defillama.com/protocol/spark-savings) ($1.58B) |
| Restaking | 10 | $3.43B | 0.91% | $6.69M | [EigenCloud](https://defillama.com/protocol/eigencloud) ($3.24B) |
| RWA | 45 | $2.26B | 0.60% | $6.16M | [Huma](https://defillama.com/protocol/huma) ($428.23M) |
| Derivatives | 52 | $1.59B | 0.42% | $4.41M | [Jupiter Perpetual Exchange](https://defillama.com/protocol/jupiter-perpetual-exchange) ($548.73M) |
| Yield Aggregator | 38 | $915.91M | 0.24% | $4.75M | [CIAN Yield Layer](https://defillama.com/protocol/cian-yield-layer) ($282.78M) |
| Liquid Restaking | 12 | $565.28M | 0.15% | $8.77M | [Kelp](https://defillama.com/protocol/kelp) ($423.16M) |
| Privacy | 9 | $535.79M | 0.14% | $1.86M | [Tornado Cash](https://defillama.com/protocol/tornado-cash) ($350.65M) |
| Chain | 11 | $466.68M | 0.12% | $10.18M | [Fraxtal](https://defillama.com/protocol/fraxtal) ($168.43M) |
| CDP Manager | 2 | $442.39M | 0.12% | $221.19M | [Defi Saver Asset Management](https://defillama.com/protocol/defi-saver-asset-management) ($436.50M) |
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
