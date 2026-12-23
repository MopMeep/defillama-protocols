# DefiLlama Protocols by TVL

A public, machine-readable snapshot of DeFi protocols tracked by [DefiLlama](https://defillama.com/protocols), sorted by total value locked (TVL). Only protocols with **at least $500,000 TVL** are included in the main dataset.

Data comes from DefiLlama's public API and is refreshed by a scheduled GitHub Action. It can also be refreshed locally with the script in `scripts/`.

## Current snapshot

<!-- STATS:START -->
- **Snapshot (UTC):** 2026-12-23 13:40:38
- **Source:** [DefiLlama `/protocols`](https://api.llama.fi/protocols) — 9,335 protocols listed
- **Included:** 1,353 protocols with TVL ≥ $500,000 (7,982 excluded, of which 3,703 have zero or missing TVL)
- **Combined TVL:** $369.34B (excluding `CEX` entries: $183.05B)
- **Median TVL of included protocols:** $5.15M
- **Coverage:** 61 categories, 339 chains
- **Protocols with 24h fees / revenue data:** 731 / 708 (blank means not reported, not zero)
<!-- STATS:END -->

## Top protocols by TVL

Top 25 of the included protocols. The full, sorted list is in [`data/protocols.csv`](data/protocols.csv).

<!-- TOP:START -->
| # | Protocol | Category | TVL | 1d % | 7d % | Chains |
|---:|---|---|---:|---:|---:|---:|
| 1 | [Binance CEX](https://defillama.com/protocol/binance-cex) | CEX | $97.61B | +1.57% | +4.95% | 46 |
| 2 | [OKX](https://defillama.com/protocol/okx) | CEX | $24.68B | +1.04% | +3.91% | 28 |
| 3 | [Lido Liquid Staking](https://defillama.com/protocol/lido-liquid-staking) | Liquid Staking | $14.61B | +2.79% | +10.94% | 5 |
| 4 | [Aave V3](https://defillama.com/protocol/aave-v3) | Lending | $12.54B | +3.34% | +7.98% | 21 |
| 5 | [Bybit](https://defillama.com/protocol/bybit) | CEX | $12.49B | +1.55% | +2.57% | 43 |
| 6 | [Robinhood](https://defillama.com/protocol/robinhood) | CEX | $9.93B | +3.07% | +8.02% | 9 |
| 7 | [Bitfinex](https://defillama.com/protocol/bitfinex) | CEX | $9.74B | +2.81% | +5.64% | 24 |
| 8 | [Morpho Blue](https://defillama.com/protocol/morpho-blue) | Lending | $8.61B | +1.81% | +5.50% | 46 |
| 9 | [SSV Network](https://defillama.com/protocol/ssv-network) | Staking Pool | $8.12B | +4.66% | +14.64% | 1 |
| 10 | [LayerZero V2](https://defillama.com/protocol/layerzero-v2) | Bridge | $7.08B | +0.99% | +1.85% | 91 |
| 11 | [Binance staked ETH](https://defillama.com/protocol/binance-staked-eth) | Liquid Staking | $5.91B | +2.84% | +11.27% | 2 |
| 12 | [WBTC](https://defillama.com/protocol/wbtc) | Bridge | $5.56B | +3.70% | +7.32% | 1 |
| 13 | [Hyperliquid Bridge](https://defillama.com/protocol/hyperliquid-bridge) | Bridge | $5.49B | +1.07% | +1.53% | 2 |
| 14 | [Ethena USDe](https://defillama.com/protocol/ethena-usde) | Basis Trading | $5.01B | +0.59% | +5.94% | 1 |
| 15 | [Gate](https://defillama.com/protocol/gate) | CEX | $4.62B | +1.18% | -4.27% | 176 |
| 16 | [Bitget](https://defillama.com/protocol/bitget) | CEX | $4.49B | +0.00% | -7.67% | 85 |
| 17 | [Sky Lending](https://defillama.com/protocol/sky-lending) | CDP | $4.37B | +1.71% | +6.78% | 1 |
| 18 | [Binance Bitcoin](https://defillama.com/protocol/binance-bitcoin) | Bridge | $3.23B | +4.39% | +7.70% | 1 |
| 19 | [EigenCloud](https://defillama.com/protocol/eigencloud) | Restaking | $3.18B | +2.76% | +9.65% | 1 |
| 20 | [Gemini](https://defillama.com/protocol/gemini) | CEX | $3.12B | +3.89% | +10.80% | 2 |
| 21 | [TENET](https://defillama.com/protocol/tenet) | Bridge | $3.12B | +0.04% | -5.90% | 1 |
| 22 | [HTX](https://defillama.com/protocol/htx) | CEX | $3.03B | +1.91% | +2.17% | 19 |
| 23 | [ether.fi Stake](https://defillama.com/protocol/ether.fi-stake) | Liquid Staking | $3.00B | +3.23% | +11.09% | 6 |
| 24 | [Bitstamp](https://defillama.com/protocol/bitstamp) | CEX | $2.97B | +0.59% | +7.35% | 25 |
| 25 | [MEXC](https://defillama.com/protocol/mexc) | CEX | $2.93B | +1.05% | +0.55% | 25 |
<!-- TOP:END -->

## TVL by category

Top 20 categories. All categories are in [`data/categories.csv`](data/categories.csv).

<!-- CATEGORIES:START -->
| Category | Protocols | Total TVL | Share | Median TVL | Largest protocol |
|---|---:|---:|---:|---:|---|
| CEX | 67 | $186.29B | 50.44% | $59.01M | [Binance CEX](https://defillama.com/protocol/binance-cex) ($97.61B) |
| Lending | 130 | $38.67B | 10.47% | $5.69M | [Aave V3](https://defillama.com/protocol/aave-v3) ($12.54B) |
| Bridge | 70 | $35.56B | 9.63% | $18.93M | [LayerZero V2](https://defillama.com/protocol/layerzero-v2) ($7.08B) |
| Liquid Staking | 119 | $34.08B | 9.23% | $9.27M | [Lido Liquid Staking](https://defillama.com/protocol/lido-liquid-staking) ($14.61B) |
| Staking Pool | 13 | $9.59B | 2.60% | $15.62M | [SSV Network](https://defillama.com/protocol/ssv-network) ($8.12B) |
| Dexs | 279 | $9.38B | 2.54% | $2.24M | [Uniswap V3](https://defillama.com/protocol/uniswap-v3) ($1.10B) |
| Canonical Bridge | 49 | $9.21B | 2.49% | $16.63M | [Arbitrum Bridge](https://defillama.com/protocol/arbitrum-bridge) ($2.50B) |
| Risk Curators | 57 | $8.46B | 2.29% | $12.90M | [Sentora Curator](https://defillama.com/protocol/sentora-curator) ($2.65B) |
| Basis Trading | 27 | $7.59B | 2.05% | $26.21M | [Ethena USDe](https://defillama.com/protocol/ethena-usde) ($5.01B) |
| Onchain Capital Allocator | 44 | $6.66B | 1.80% | $19.29M | [Spark Liquidity Layer](https://defillama.com/protocol/spark-liquidity-layer) ($1.31B) |
| CDP | 37 | $5.74B | 1.55% | $2.67M | [Sky Lending](https://defillama.com/protocol/sky-lending) ($4.37B) |
| Restaking | 10 | $3.44B | 0.93% | $6.49M | [EigenCloud](https://defillama.com/protocol/eigencloud) ($3.18B) |
| Yield | 94 | $3.31B | 0.90% | $2.86M | [Spark Savings](https://defillama.com/protocol/spark-savings) ($1.42B) |
| RWA | 45 | $2.23B | 0.60% | $5.79M | [Huma](https://defillama.com/protocol/huma) ($407.75M) |
| Derivatives | 53 | $1.59B | 0.43% | $4.15M | [Jupiter Perpetual Exchange](https://defillama.com/protocol/jupiter-perpetual-exchange) ($545.64M) |
| Yield Aggregator | 38 | $905.49M | 0.25% | $4.73M | [CIAN Yield Layer](https://defillama.com/protocol/cian-yield-layer) ($267.25M) |
| Liquid Restaking | 12 | $564.93M | 0.15% | $8.63M | [Kelp](https://defillama.com/protocol/kelp) ($424.38M) |
| Privacy | 9 | $537.37M | 0.15% | $1.81M | [Tornado Cash](https://defillama.com/protocol/tornado-cash) ($360.17M) |
| Chain | 11 | $469.76M | 0.13% | $10.12M | [Fraxtal](https://defillama.com/protocol/fraxtal) ($170.32M) |
| CDP Manager | 2 | $432.33M | 0.12% | $216.16M | [Defi Saver Asset Management](https://defillama.com/protocol/defi-saver-asset-management) ($426.56M) |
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
