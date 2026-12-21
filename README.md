# DefiLlama Protocols by TVL

A public, machine-readable snapshot of DeFi protocols tracked by [DefiLlama](https://defillama.com/protocols), sorted by total value locked (TVL). Only protocols with **at least $500,000 TVL** are included in the main dataset.

Data comes from DefiLlama's public API and is refreshed by a scheduled GitHub Action. It can also be refreshed locally with the script in `scripts/`.

## Current snapshot

<!-- STATS:START -->
- **Snapshot (UTC):** 2026-12-21 15:03:35
- **Source:** [DefiLlama `/protocols`](https://api.llama.fi/protocols) — 9,307 protocols listed
- **Included:** 1,344 protocols with TVL ≥ $500,000 (7,963 excluded, of which 3,708 have zero or missing TVL)
- **Combined TVL:** $362.19B (excluding `CEX` entries: $179.60B)
- **Median TVL of included protocols:** $5.08M
- **Coverage:** 61 categories, 338 chains
- **Protocols with 24h fees / revenue data:** 723 / 701 (blank means not reported, not zero)
<!-- STATS:END -->

## Top protocols by TVL

Top 25 of the included protocols. The full, sorted list is in [`data/protocols.csv`](data/protocols.csv).

<!-- TOP:START -->
| # | Protocol | Category | TVL | 1d % | 7d % | Chains |
|---:|---|---|---:|---:|---:|---:|
| 1 | [Binance CEX](https://defillama.com/protocol/binance-cex) | CEX | $95.85B | -2.74% | -0.68% | 46 |
| 2 | [OKX](https://defillama.com/protocol/okx) | CEX | $24.29B | -2.56% | -0.90% | 28 |
| 3 | [Lido Liquid Staking](https://defillama.com/protocol/lido-liquid-staking) | Liquid Staking | $14.34B | -4.12% | +2.48% | 5 |
| 4 | [Bybit](https://defillama.com/protocol/bybit) | CEX | $12.29B | -2.49% | -1.70% | 43 |
| 5 | [Aave V3](https://defillama.com/protocol/aave-v3) | Lending | $12.26B | -4.33% | -1.49% | 21 |
| 6 | [Robinhood](https://defillama.com/protocol/robinhood) | CEX | $9.59B | -4.77% | -1.43% | 9 |
| 7 | [Bitfinex](https://defillama.com/protocol/bitfinex) | CEX | $9.28B | -4.25% | -5.61% | 24 |
| 8 | [Morpho Blue](https://defillama.com/protocol/morpho-blue) | Lending | $8.50B | -1.88% | +1.53% | 46 |
| 9 | [SSV Network](https://defillama.com/protocol/ssv-network) | Staking Pool | $7.91B | -4.01% | +5.46% | 1 |
| 10 | [LayerZero V2](https://defillama.com/protocol/layerzero-v2) | Bridge | $6.99B | -0.97% | +0.12% | 91 |
| 11 | [Binance staked ETH](https://defillama.com/protocol/binance-staked-eth) | Liquid Staking | $5.80B | -5.07% | +2.83% | 2 |
| 12 | [Hyperliquid Bridge](https://defillama.com/protocol/hyperliquid-bridge) | Bridge | $5.45B | -0.43% | -0.20% | 2 |
| 13 | [WBTC](https://defillama.com/protocol/wbtc) | Bridge | $5.31B | -3.00% | -3.56% | 1 |
| 14 | [Ethena USDe](https://defillama.com/protocol/ethena-usde) | Basis Trading | $4.92B | +2.06% | +3.50% | 1 |
| 15 | [Gate](https://defillama.com/protocol/gate) | CEX | $4.57B | -5.17% | -8.57% | 176 |
| 16 | [Bitget](https://defillama.com/protocol/bitget) | CEX | $4.51B | -4.05% | -10.05% | 85 |
| 17 | [Sky Lending](https://defillama.com/protocol/sky-lending) | CDP | $4.34B | -1.91% | +9.01% | 1 |
| 18 | [TENET](https://defillama.com/protocol/tenet) | Bridge | $3.13B | -1.21% | -7.83% | 1 |
| 19 | [EigenCloud](https://defillama.com/protocol/eigencloud) | Restaking | $3.12B | -5.05% | +2.07% | 1 |
| 20 | [Binance Bitcoin](https://defillama.com/protocol/binance-bitcoin) | Bridge | $3.07B | -4.42% | -3.57% | 1 |
| 21 | [HTX](https://defillama.com/protocol/htx) | CEX | $2.98B | -1.17% | +0.48% | 19 |
| 22 | [Bitstamp](https://defillama.com/protocol/bitstamp) | CEX | $2.96B | -5.11% | +1.39% | 25 |
| 23 | [ether.fi Stake](https://defillama.com/protocol/ether.fi-stake) | Liquid Staking | $2.94B | -5.00% | +4.35% | 6 |
| 24 | [Gemini](https://defillama.com/protocol/gemini) | CEX | $2.91B | -3.20% | -2.90% | 2 |
| 25 | [MEXC](https://defillama.com/protocol/mexc) | CEX | $2.90B | -1.96% | -2.25% | 25 |
<!-- TOP:END -->

## TVL by category

Top 20 categories. All categories are in [`data/categories.csv`](data/categories.csv).

<!-- CATEGORIES:START -->
| Category | Protocols | Total TVL | Share | Median TVL | Largest protocol |
|---|---:|---:|---:|---:|---|
| CEX | 66 | $182.59B | 50.41% | $53.12M | [Binance CEX](https://defillama.com/protocol/binance-cex) ($95.85B) |
| Lending | 130 | $37.83B | 10.44% | $5.69M | [Aave V3](https://defillama.com/protocol/aave-v3) ($12.26B) |
| Bridge | 70 | $34.70B | 9.58% | $18.40M | [LayerZero V2](https://defillama.com/protocol/layerzero-v2) ($6.99B) |
| Liquid Staking | 117 | $33.44B | 9.23% | $10.34M | [Lido Liquid Staking](https://defillama.com/protocol/lido-liquid-staking) ($14.34B) |
| Staking Pool | 13 | $9.32B | 2.57% | $15.27M | [SSV Network](https://defillama.com/protocol/ssv-network) ($7.91B) |
| Dexs | 276 | $9.26B | 2.56% | $2.31M | [Uniswap V3](https://defillama.com/protocol/uniswap-v3) ($1.08B) |
| Canonical Bridge | 50 | $9.13B | 2.52% | $15.48M | [Arbitrum Bridge](https://defillama.com/protocol/arbitrum-bridge) ($2.44B) |
| Risk Curators | 57 | $8.29B | 2.29% | $12.83M | [Sentora Curator](https://defillama.com/protocol/sentora-curator) ($2.60B) |
| Basis Trading | 27 | $7.49B | 2.07% | $26.73M | [Ethena USDe](https://defillama.com/protocol/ethena-usde) ($4.92B) |
| Onchain Capital Allocator | 43 | $6.59B | 1.82% | $20.14M | [Spark Liquidity Layer](https://defillama.com/protocol/spark-liquidity-layer) ($1.32B) |
| CDP | 36 | $5.71B | 1.58% | $2.71M | [Sky Lending](https://defillama.com/protocol/sky-lending) ($4.34B) |
| Restaking | 10 | $3.44B | 0.95% | $6.38M | [EigenCloud](https://defillama.com/protocol/eigencloud) ($3.12B) |
| Yield | 94 | $3.28B | 0.91% | $2.78M | [Spark Savings](https://defillama.com/protocol/spark-savings) ($1.42B) |
| RWA | 44 | $2.18B | 0.60% | $5.35M | [Huma](https://defillama.com/protocol/huma) ($377.59M) |
| Derivatives | 53 | $1.56B | 0.43% | $4.10M | [Jupiter Perpetual Exchange](https://defillama.com/protocol/jupiter-perpetual-exchange) ($528.40M) |
| Yield Aggregator | 38 | $902.89M | 0.25% | $5.31M | [CIAN Yield Layer](https://defillama.com/protocol/cian-yield-layer) ($262.92M) |
| Privacy | 9 | $553.94M | 0.15% | $1.83M | [Tornado Cash](https://defillama.com/protocol/tornado-cash) ($377.87M) |
| Liquid Restaking | 12 | $553.73M | 0.15% | $8.42M | [Kelp](https://defillama.com/protocol/kelp) ($416.78M) |
| Chain | 11 | $467.27M | 0.13% | $9.72M | [Fraxtal](https://defillama.com/protocol/fraxtal) ($171.66M) |
| CDP Manager | 2 | $417.88M | 0.12% | $208.94M | [Defi Saver Asset Management](https://defillama.com/protocol/defi-saver-asset-management) ($412.25M) |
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
