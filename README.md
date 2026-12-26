# DefiLlama Protocols by TVL

A public, machine-readable snapshot of DeFi protocols tracked by [DefiLlama](https://defillama.com/protocols), sorted by total value locked (TVL). Only protocols with **at least $500,000 TVL** are included in the main dataset.

Data comes from DefiLlama's public API and is refreshed by a scheduled GitHub Action. It can also be refreshed locally with the script in `scripts/`.

## Current snapshot

<!-- STATS:START -->
- **Snapshot (UTC):** 2026-12-26 12:55:40
- **Source:** [DefiLlama `/protocols`](https://api.llama.fi/protocols) — 9,355 protocols listed
- **Included:** 1,349 protocols with TVL ≥ $500,000 (8,006 excluded, of which 3,709 have zero or missing TVL)
- **Combined TVL:** $381.87B (excluding `CEX` entries: $191.00B)
- **Median TVL of included protocols:** $5.17M
- **Coverage:** 61 categories, 340 chains
- **Protocols with 24h fees / revenue data:** 735 / 713 (blank means not reported, not zero)
<!-- STATS:END -->

## Top protocols by TVL

Top 25 of the included protocols. The full, sorted list is in [`data/protocols.csv`](data/protocols.csv).

<!-- TOP:START -->
| # | Protocol | Category | TVL | 1d % | 7d % | Chains |
|---:|---|---|---:|---:|---:|---:|
| 1 | [Binance CEX](https://defillama.com/protocol/binance-cex) | CEX | $100.00B | -1.04% | +2.03% | 46 |
| 2 | [OKX](https://defillama.com/protocol/okx) | CEX | $25.08B | -1.36% | +0.43% | 28 |
| 3 | [Lido Liquid Staking](https://defillama.com/protocol/lido-liquid-staking) | Liquid Staking | $15.17B | -1.33% | +0.23% | 5 |
| 4 | [Aave V3](https://defillama.com/protocol/aave-v3) | Lending | $12.97B | -1.96% | +1.12% | 21 |
| 5 | [Bybit](https://defillama.com/protocol/bybit) | CEX | $12.67B | -1.44% | +0.40% | 43 |
| 6 | [Robinhood](https://defillama.com/protocol/robinhood) | CEX | $10.35B | -1.76% | +3.17% | 9 |
| 7 | [Bitfinex](https://defillama.com/protocol/bitfinex) | CEX | $9.91B | -3.79% | +2.61% | 24 |
| 8 | [Morpho Blue](https://defillama.com/protocol/morpho-blue) | Lending | $8.78B | -1.16% | +1.73% | 46 |
| 9 | [SSV Network](https://defillama.com/protocol/ssv-network) | Staking Pool | $8.39B | -0.40% | +1.76% | 1 |
| 10 | [LayerZero V2](https://defillama.com/protocol/layerzero-v2) | Bridge | $7.09B | -0.86% | +1.51% | 91 |
| 11 | [Binance staked ETH](https://defillama.com/protocol/binance-staked-eth) | Liquid Staking | $6.14B | -2.02% | +0.66% | 2 |
| 12 | [WBTC](https://defillama.com/protocol/wbtc) | Bridge | $5.82B | -1.77% | +5.08% | 1 |
| 13 | [Hyperliquid Bridge](https://defillama.com/protocol/hyperliquid-bridge) | Bridge | $5.48B | +0.17% | -0.31% | 2 |
| 14 | [Coinbase Bridge](https://defillama.com/protocol/coinbase-bridge) | Bridge | $5.46B | -2.94% | +194.44% | 5 |
| 15 | [Ethena USDe](https://defillama.com/protocol/ethena-usde) | Basis Trading | $5.07B | +0.19% | +6.45% | 1 |
| 16 | [Gate](https://defillama.com/protocol/gate) | CEX | $4.75B | -1.42% | -6.53% | 176 |
| 17 | [Bitget](https://defillama.com/protocol/bitget) | CEX | $4.71B | -1.30% | -6.03% | 85 |
| 18 | [Sky Lending](https://defillama.com/protocol/sky-lending) | CDP | $4.58B | +4.59% | +5.06% | 1 |
| 19 | [Binance Bitcoin](https://defillama.com/protocol/binance-bitcoin) | Bridge | $3.36B | -2.73% | +4.24% | 1 |
| 20 | [EigenCloud](https://defillama.com/protocol/eigencloud) | Restaking | $3.31B | -2.01% | +0.82% | 1 |
| 21 | [Gemini](https://defillama.com/protocol/gemini) | CEX | $3.30B | -1.86% | +7.22% | 2 |
| 22 | [Bitstamp](https://defillama.com/protocol/bitstamp) | CEX | $3.19B | -1.51% | +2.53% | 25 |
| 23 | [ether.fi Stake](https://defillama.com/protocol/ether.fi-stake) | Liquid Staking | $3.11B | -1.98% | +1.03% | 6 |
| 24 | [HTX](https://defillama.com/protocol/htx) | CEX | $3.07B | -0.58% | +1.39% | 19 |
| 25 | [TENET](https://defillama.com/protocol/tenet) | Bridge | $3.02B | -1.48% | -4.92% | 1 |
<!-- TOP:END -->

## TVL by category

Top 20 categories. All categories are in [`data/categories.csv`](data/categories.csv).

<!-- CATEGORIES:START -->
| Category | Protocols | Total TVL | Share | Median TVL | Largest protocol |
|---|---:|---:|---:|---:|---|
| CEX | 66 | $190.87B | 49.98% | $57.24M | [Binance CEX](https://defillama.com/protocol/binance-cex) ($100.00B) |
| Lending | 132 | $39.75B | 10.41% | $5.60M | [Aave V3](https://defillama.com/protocol/aave-v3) ($12.97B) |
| Bridge | 70 | $39.72B | 10.40% | $19.24M | [LayerZero V2](https://defillama.com/protocol/layerzero-v2) ($7.09B) |
| Liquid Staking | 119 | $35.11B | 9.20% | $10.26M | [Lido Liquid Staking](https://defillama.com/protocol/lido-liquid-staking) ($15.17B) |
| Staking Pool | 13 | $9.95B | 2.61% | $15.79M | [SSV Network](https://defillama.com/protocol/ssv-network) ($8.39B) |
| Dexs | 275 | $9.61B | 2.52% | $2.24M | [Uniswap V3](https://defillama.com/protocol/uniswap-v3) ($1.12B) |
| Canonical Bridge | 49 | $9.29B | 2.43% | $17.08M | [Arbitrum Bridge](https://defillama.com/protocol/arbitrum-bridge) ($2.56B) |
| Risk Curators | 57 | $8.55B | 2.24% | $12.96M | [Sentora Curator](https://defillama.com/protocol/sentora-curator) ($2.68B) |
| Basis Trading | 27 | $7.66B | 2.01% | $26.25M | [Ethena USDe](https://defillama.com/protocol/ethena-usde) ($5.07B) |
| Onchain Capital Allocator | 45 | $6.81B | 1.78% | $18.85M | [Veda](https://defillama.com/protocol/veda) ($1.34B) |
| CDP | 37 | $6.00B | 1.57% | $2.75M | [Sky Lending](https://defillama.com/protocol/sky-lending) ($4.58B) |
| Restaking | 10 | $3.50B | 0.92% | $6.72M | [EigenCloud](https://defillama.com/protocol/eigencloud) ($3.31B) |
| Yield | 94 | $3.49B | 0.91% | $2.95M | [Spark Savings](https://defillama.com/protocol/spark-savings) ($1.59B) |
| RWA | 45 | $2.26B | 0.59% | $5.96M | [Huma](https://defillama.com/protocol/huma) ($427.23M) |
| Derivatives | 52 | $1.60B | 0.42% | $4.41M | [Jupiter Perpetual Exchange](https://defillama.com/protocol/jupiter-perpetual-exchange) ($554.82M) |
| Yield Aggregator | 38 | $928.65M | 0.24% | $4.79M | [CIAN Yield Layer](https://defillama.com/protocol/cian-yield-layer) ($282.07M) |
| Liquid Restaking | 12 | $582.36M | 0.15% | $8.87M | [Kelp](https://defillama.com/protocol/kelp) ($436.48M) |
| Privacy | 9 | $544.85M | 0.14% | $1.95M | [Tornado Cash](https://defillama.com/protocol/tornado-cash) ($360.54M) |
| Chain | 11 | $503.40M | 0.13% | $10.61M | [Fraxtal](https://defillama.com/protocol/fraxtal) ($196.05M) |
| CDP Manager | 2 | $450.49M | 0.12% | $225.25M | [Defi Saver Asset Management](https://defillama.com/protocol/defi-saver-asset-management) ($444.49M) |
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
