# DefiLlama Protocols by TVL

A public, machine-readable snapshot of DeFi protocols tracked by [DefiLlama](https://defillama.com/protocols), sorted by total value locked (TVL). Only protocols with **at least $500,000 TVL** are included in the main dataset.

Data comes from DefiLlama's public API and is refreshed by a scheduled GitHub Action. It can also be refreshed locally with the script in `scripts/`.

## Current snapshot

<!-- STATS:START -->
- **Snapshot (UTC):** 2026-12-22 13:54:50
- **Source:** [DefiLlama `/protocols`](https://api.llama.fi/protocols) — 9,322 protocols listed
- **Included:** 1,349 protocols with TVL ≥ $500,000 (7,973 excluded, of which 3,710 have zero or missing TVL)
- **Combined TVL:** $362.26B (excluding `CEX` entries: $179.51B)
- **Median TVL of included protocols:** $5.15M
- **Coverage:** 61 categories, 338 chains
- **Protocols with 24h fees / revenue data:** 725 / 701 (blank means not reported, not zero)
<!-- STATS:END -->

## Top protocols by TVL

Top 25 of the included protocols. The full, sorted list is in [`data/protocols.csv`](data/protocols.csv).

<!-- TOP:START -->
| # | Protocol | Category | TVL | 1d % | 7d % | Chains |
|---:|---|---|---:|---:|---:|---:|
| 1 | [Binance CEX](https://defillama.com/protocol/binance-cex) | CEX | $95.87B | -0.02% | +1.22% | 46 |
| 2 | [OKX](https://defillama.com/protocol/okx) | CEX | $24.36B | +0.08% | +1.13% | 28 |
| 3 | [Lido Liquid Staking](https://defillama.com/protocol/lido-liquid-staking) | Liquid Staking | $14.18B | -1.58% | +5.89% | 5 |
| 4 | [Bybit](https://defillama.com/protocol/bybit) | CEX | $12.25B | -0.75% | -0.81% | 43 |
| 5 | [Aave V3](https://defillama.com/protocol/aave-v3) | Lending | $12.13B | -1.46% | +0.85% | 21 |
| 6 | [Robinhood](https://defillama.com/protocol/robinhood) | CEX | $9.60B | -0.04% | +2.19% | 9 |
| 7 | [Bitfinex](https://defillama.com/protocol/bitfinex) | CEX | $9.45B | +1.74% | -1.76% | 24 |
| 8 | [Morpho Blue](https://defillama.com/protocol/morpho-blue) | Lending | $8.43B | -1.04% | +2.16% | 46 |
| 9 | [SSV Network](https://defillama.com/protocol/ssv-network) | Staking Pool | $7.86B | -1.47% | +11.83% | 1 |
| 10 | [LayerZero V2](https://defillama.com/protocol/layerzero-v2) | Bridge | $7.01B | +0.11% | +1.44% | 91 |
| 11 | [Binance staked ETH](https://defillama.com/protocol/binance-staked-eth) | Liquid Staking | $5.74B | -1.04% | +6.42% | 2 |
| 12 | [Hyperliquid Bridge](https://defillama.com/protocol/hyperliquid-bridge) | Bridge | $5.43B | -0.50% | +0.26% | 2 |
| 13 | [WBTC](https://defillama.com/protocol/wbtc) | Bridge | $5.36B | +0.61% | +0.61% | 1 |
| 14 | [Ethena USDe](https://defillama.com/protocol/ethena-usde) | Basis Trading | $4.98B | +1.53% | +4.60% | 1 |
| 15 | [Gate](https://defillama.com/protocol/gate) | CEX | $4.59B | +0.14% | -5.64% | 176 |
| 16 | [Bitget](https://defillama.com/protocol/bitget) | CEX | $4.49B | -0.87% | -8.15% | 85 |
| 17 | [Sky Lending](https://defillama.com/protocol/sky-lending) | CDP | $4.30B | -0.88% | +4.24% | 1 |
| 18 | [TENET](https://defillama.com/protocol/tenet) | Bridge | $3.11B | -1.00% | -4.75% | 1 |
| 19 | [Binance Bitcoin](https://defillama.com/protocol/binance-bitcoin) | Bridge | $3.09B | +0.61% | +0.10% | 1 |
| 20 | [EigenCloud](https://defillama.com/protocol/eigencloud) | Restaking | $3.09B | -1.49% | +5.59% | 1 |
| 21 | [HTX](https://defillama.com/protocol/htx) | CEX | $2.97B | +0.20% | +0.58% | 19 |
| 22 | [Bitstamp](https://defillama.com/protocol/bitstamp) | CEX | $2.95B | -0.63% | +2.83% | 25 |
| 23 | [Gemini](https://defillama.com/protocol/gemini) | CEX | $2.92B | +0.16% | +0.66% | 2 |
| 24 | [ether.fi Stake](https://defillama.com/protocol/ether.fi-stake) | Liquid Staking | $2.90B | -1.58% | +6.52% | 6 |
| 25 | [MEXC](https://defillama.com/protocol/mexc) | CEX | $2.89B | -0.48% | -1.52% | 25 |
<!-- TOP:END -->

## TVL by category

Top 20 categories. All categories are in [`data/categories.csv`](data/categories.csv).

<!-- CATEGORIES:START -->
| Category | Protocols | Total TVL | Share | Median TVL | Largest protocol |
|---|---:|---:|---:|---:|---|
| CEX | 66 | $182.75B | 50.45% | $53.88M | [Binance CEX](https://defillama.com/protocol/binance-cex) ($95.87B) |
| Lending | 130 | $37.79B | 10.43% | $5.69M | [Aave V3](https://defillama.com/protocol/aave-v3) ($12.13B) |
| Bridge | 70 | $34.84B | 9.62% | $18.67M | [LayerZero V2](https://defillama.com/protocol/layerzero-v2) ($7.01B) |
| Liquid Staking | 116 | $33.14B | 9.15% | $10.60M | [Lido Liquid Staking](https://defillama.com/protocol/lido-liquid-staking) ($14.18B) |
| Dexs | 275 | $9.30B | 2.57% | $2.26M | [Uniswap V3](https://defillama.com/protocol/uniswap-v3) ($1.09B) |
| Staking Pool | 13 | $9.27B | 2.56% | $15.66M | [SSV Network](https://defillama.com/protocol/ssv-network) ($7.86B) |
| Canonical Bridge | 51 | $9.16B | 2.53% | $15.11M | [Arbitrum Bridge](https://defillama.com/protocol/arbitrum-bridge) ($2.45B) |
| Risk Curators | 57 | $8.38B | 2.31% | $12.81M | [Sentora Curator](https://defillama.com/protocol/sentora-curator) ($2.62B) |
| Basis Trading | 27 | $7.54B | 2.08% | $26.18M | [Ethena USDe](https://defillama.com/protocol/ethena-usde) ($4.98B) |
| Onchain Capital Allocator | 44 | $6.60B | 1.82% | $19.16M | [Spark Liquidity Layer](https://defillama.com/protocol/spark-liquidity-layer) ($1.30B) |
| CDP | 37 | $5.64B | 1.56% | $2.60M | [Sky Lending](https://defillama.com/protocol/sky-lending) ($4.30B) |
| Restaking | 10 | $3.36B | 0.93% | $6.38M | [EigenCloud](https://defillama.com/protocol/eigencloud) ($3.09B) |
| Yield | 94 | $3.30B | 0.91% | $2.83M | [Spark Savings](https://defillama.com/protocol/spark-savings) ($1.43B) |
| RWA | 45 | $2.19B | 0.61% | $5.59M | [Huma](https://defillama.com/protocol/huma) ($379.28M) |
| Derivatives | 53 | $1.56B | 0.43% | $4.17M | [Jupiter Perpetual Exchange](https://defillama.com/protocol/jupiter-perpetual-exchange) ($531.05M) |
| Yield Aggregator | 38 | $902.41M | 0.25% | $5.42M | [CIAN Yield Layer](https://defillama.com/protocol/cian-yield-layer) ($262.32M) |
| Liquid Restaking | 12 | $547.76M | 0.15% | $8.36M | [Kelp](https://defillama.com/protocol/kelp) ($412.28M) |
| Privacy | 9 | $543.08M | 0.15% | $1.83M | [Tornado Cash](https://defillama.com/protocol/tornado-cash) ($364.80M) |
| Chain | 11 | $476.70M | 0.13% | $9.53M | [Fraxtal](https://defillama.com/protocol/fraxtal) ($169.33M) |
| CDP Manager | 2 | $418.24M | 0.12% | $209.12M | [Defi Saver Asset Management](https://defillama.com/protocol/defi-saver-asset-management) ($412.66M) |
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
