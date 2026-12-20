# DefiLlama Protocols by TVL

A public, machine-readable snapshot of DeFi protocols tracked by [DefiLlama](https://defillama.com/protocols), sorted by total value locked (TVL). Only protocols with **at least $500,000 TVL** are included in the main dataset.

Data comes from DefiLlama's public API and is refreshed by a scheduled GitHub Action. It can also be refreshed locally with the script in `scripts/`.

## Current snapshot

<!-- STATS:START -->
- **Snapshot (UTC):** 2026-12-20 12:05:12
- **Source:** [DefiLlama `/protocols`](https://api.llama.fi/protocols) — 9,307 protocols listed
- **Included:** 1,358 protocols with TVL ≥ $500,000 (7,949 excluded, of which 3,704 have zero or missing TVL)
- **Combined TVL:** $370.67B (excluding `CEX` entries: $184.01B)
- **Median TVL of included protocols:** $4.88M
- **Coverage:** 61 categories, 338 chains
- **Protocols with 24h fees / revenue data:** 731 / 709 (blank means not reported, not zero)
<!-- STATS:END -->

## Top protocols by TVL

Top 25 of the included protocols. The full, sorted list is in [`data/protocols.csv`](data/protocols.csv).

<!-- TOP:START -->
| # | Protocol | Category | TVL | 1d % | 7d % | Chains |
|---:|---|---|---:|---:|---:|---:|
| 1 | [Binance CEX](https://defillama.com/protocol/binance-cex) | CEX | $97.62B | -0.41% | -0.53% | 46 |
| 2 | [OKX](https://defillama.com/protocol/okx) | CEX | $24.71B | -1.04% | -0.29% | 28 |
| 3 | [Lido Liquid Staking](https://defillama.com/protocol/lido-liquid-staking) | Liquid Staking | $14.91B | -1.52% | +3.77% | 5 |
| 4 | [Aave V3](https://defillama.com/protocol/aave-v3) | Lending | $12.66B | -1.27% | -0.08% | 21 |
| 5 | [Bybit](https://defillama.com/protocol/bybit) | CEX | $12.49B | -1.06% | -0.72% | 42 |
| 6 | [Robinhood](https://defillama.com/protocol/robinhood) | CEX | $9.90B | -1.27% | -0.51% | 9 |
| 7 | [Bitfinex](https://defillama.com/protocol/bitfinex) | CEX | $9.53B | -1.36% | -5.83% | 24 |
| 8 | [Morpho Blue](https://defillama.com/protocol/morpho-blue) | Lending | $8.59B | -0.36% | +1.68% | 46 |
| 9 | [SSV Network](https://defillama.com/protocol/ssv-network) | Staking Pool | $8.24B | -0.05% | +9.56% | 1 |
| 10 | [LayerZero V2](https://defillama.com/protocol/layerzero-v2) | Bridge | $7.02B | +0.40% | +1.19% | 91 |
| 11 | [Binance staked ETH](https://defillama.com/protocol/binance-staked-eth) | Liquid Staking | $6.02B | -1.19% | +4.41% | 2 |
| 12 | [Hyperliquid Bridge](https://defillama.com/protocol/hyperliquid-bridge) | Bridge | $5.47B | -0.43% | +0.34% | 2 |
| 13 | [WBTC](https://defillama.com/protocol/wbtc) | Bridge | $5.47B | -1.26% | -2.65% | 1 |
| 14 | [Gate](https://defillama.com/protocol/gate) | CEX | $4.85B | -4.48% | -5.04% | 176 |
| 15 | [Ethena USDe](https://defillama.com/protocol/ethena-usde) | Basis Trading | $4.81B | +0.97% | +1.57% | 1 |
| 16 | [Bitget](https://defillama.com/protocol/bitget) | CEX | $4.73B | -5.68% | -7.74% | 85 |
| 17 | [Sky Lending](https://defillama.com/protocol/sky-lending) | CDP | $4.36B | +0.07% | +8.99% | 1 |
| 18 | [EigenCloud](https://defillama.com/protocol/eigencloud) | Restaking | $3.24B | -1.19% | +3.56% | 1 |
| 19 | [TENET](https://defillama.com/protocol/tenet) | Bridge | $3.17B | -0.19% | -5.88% | 1 |
| 20 | [Binance Bitcoin](https://defillama.com/protocol/binance-bitcoin) | Bridge | $3.16B | -1.26% | -2.66% | 1 |
| 21 | [Bitstamp](https://defillama.com/protocol/bitstamp) | CEX | $3.07B | -1.33% | +5.39% | 25 |
| 22 | [ether.fi Stake](https://defillama.com/protocol/ether.fi-stake) | Liquid Staking | $3.05B | -1.20% | +5.90% | 6 |
| 23 | [HTX](https://defillama.com/protocol/htx) | CEX | $3.01B | -0.51% | +1.83% | 19 |
| 24 | [Gemini](https://defillama.com/protocol/gemini) | CEX | $3.00B | -1.95% | -1.80% | 2 |
| 25 | [MEXC](https://defillama.com/protocol/mexc) | CEX | $2.96B | -0.94% | -0.05% | 25 |
<!-- TOP:END -->

## TVL by category

Top 20 categories. All categories are in [`data/categories.csv`](data/categories.csv).

<!-- CATEGORIES:START -->
| Category | Protocols | Total TVL | Share | Median TVL | Largest protocol |
|---|---:|---:|---:|---:|---|
| CEX | 66 | $186.67B | 50.36% | $55.52M | [Binance CEX](https://defillama.com/protocol/binance-cex) ($97.62B) |
| Lending | 131 | $39.16B | 10.56% | $5.74M | [Aave V3](https://defillama.com/protocol/aave-v3) ($12.66B) |
| Bridge | 72 | $35.30B | 9.52% | $18.10M | [LayerZero V2](https://defillama.com/protocol/layerzero-v2) ($7.02B) |
| Liquid Staking | 121 | $34.62B | 9.34% | $8.53M | [Lido Liquid Staking](https://defillama.com/protocol/lido-liquid-staking) ($14.91B) |
| Staking Pool | 14 | $9.71B | 2.62% | $15.80M | [SSV Network](https://defillama.com/protocol/ssv-network) ($8.24B) |
| Dexs | 277 | $9.49B | 2.56% | $2.27M | [Uniswap V3](https://defillama.com/protocol/uniswap-v3) ($1.11B) |
| Canonical Bridge | 50 | $9.48B | 2.56% | $15.88M | [Arbitrum Bridge](https://defillama.com/protocol/arbitrum-bridge) ($2.51B) |
| Risk Curators | 57 | $8.32B | 2.25% | $12.95M | [Sentora Curator](https://defillama.com/protocol/sentora-curator) ($2.61B) |
| Basis Trading | 27 | $7.38B | 1.99% | $26.60M | [Ethena USDe](https://defillama.com/protocol/ethena-usde) ($4.81B) |
| Onchain Capital Allocator | 43 | $6.63B | 1.79% | $20.30M | [Spark Liquidity Layer](https://defillama.com/protocol/spark-liquidity-layer) ($1.30B) |
| CDP | 36 | $5.76B | 1.55% | $2.76M | [Sky Lending](https://defillama.com/protocol/sky-lending) ($4.36B) |
| Restaking | 10 | $3.57B | 0.96% | $6.47M | [EigenCloud](https://defillama.com/protocol/eigencloud) ($3.24B) |
| Yield | 93 | $3.31B | 0.89% | $2.94M | [Spark Savings](https://defillama.com/protocol/spark-savings) ($1.42B) |
| RWA | 45 | $2.18B | 0.59% | $5.22M | [Huma](https://defillama.com/protocol/huma) ($379.50M) |
| Derivatives | 54 | $1.58B | 0.43% | $4.01M | [Jupiter Perpetual Exchange](https://defillama.com/protocol/jupiter-perpetual-exchange) ($543.04M) |
| Yield Aggregator | 39 | $909.25M | 0.25% | $5.02M | [CIAN Yield Layer](https://defillama.com/protocol/cian-yield-layer) ($264.36M) |
| Liquid Restaking | 13 | $579.19M | 0.16% | $8.67M | [Kelp](https://defillama.com/protocol/kelp) ($435.60M) |
| Privacy | 9 | $578.35M | 0.16% | $1.84M | [Tornado Cash](https://defillama.com/protocol/tornado-cash) ($401.14M) |
| Chain | 11 | $471.85M | 0.13% | $9.87M | [Fraxtal](https://defillama.com/protocol/fraxtal) ($166.89M) |
| CDP Manager | 2 | $434.52M | 0.12% | $217.26M | [Defi Saver Asset Management](https://defillama.com/protocol/defi-saver-asset-management) ($428.67M) |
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
