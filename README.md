# DefiLlama Protocols by TVL

A public, machine-readable snapshot of DeFi protocols tracked by [DefiLlama](https://defillama.com/protocols), sorted by total value locked (TVL). Only protocols with **at least $500,000 TVL** are included in the main dataset.

Data comes from DefiLlama's public API and is refreshed by a scheduled GitHub Action. It can also be refreshed locally with the script in `scripts/`.

## Current snapshot

<!-- STATS:START -->
- **Snapshot (UTC):** 2026-12-25 13:38:46
- **Source:** [DefiLlama `/protocols`](https://api.llama.fi/protocols) — 9,352 protocols listed
- **Included:** 1,359 protocols with TVL ≥ $500,000 (7,993 excluded, of which 3,711 have zero or missing TVL)
- **Combined TVL:** $387.23B (excluding `CEX` entries: $193.31B)
- **Median TVL of included protocols:** $5.16M
- **Coverage:** 61 categories, 340 chains
- **Protocols with 24h fees / revenue data:** 742 / 719 (blank means not reported, not zero)
<!-- STATS:END -->

## Top protocols by TVL

Top 25 of the included protocols. The full, sorted list is in [`data/protocols.csv`](data/protocols.csv).

<!-- TOP:START -->
| # | Protocol | Category | TVL | 1d % | 7d % | Chains |
|---:|---|---|---:|---:|---:|---:|
| 1 | [Binance CEX](https://defillama.com/protocol/binance-cex) | CEX | $101.32B | +2.23% | +6.82% | 46 |
| 2 | [OKX](https://defillama.com/protocol/okx) | CEX | $25.50B | +2.22% | +5.68% | 28 |
| 3 | [Lido Liquid Staking](https://defillama.com/protocol/lido-liquid-staking) | Liquid Staking | $15.54B | +3.25% | +11.45% | 5 |
| 4 | [Aave V3](https://defillama.com/protocol/aave-v3) | Lending | $13.20B | +2.97% | +9.35% | 21 |
| 5 | [Bybit](https://defillama.com/protocol/bybit) | CEX | $12.80B | +1.22% | +4.57% | 43 |
| 6 | [Robinhood](https://defillama.com/protocol/robinhood) | CEX | $10.56B | +3.80% | +11.77% | 9 |
| 7 | [Bitfinex](https://defillama.com/protocol/bitfinex) | CEX | $10.30B | +4.19% | +9.22% | 24 |
| 8 | [Morpho Blue](https://defillama.com/protocol/morpho-blue) | Lending | $8.89B | +2.09% | +6.56% | 46 |
| 9 | [SSV Network](https://defillama.com/protocol/ssv-network) | Staking Pool | $8.62B | +3.18% | +15.64% | 1 |
| 10 | [LayerZero V2](https://defillama.com/protocol/layerzero-v2) | Bridge | $7.16B | +0.22% | +3.71% | 91 |
| 11 | [Binance staked ETH](https://defillama.com/protocol/binance-staked-eth) | Liquid Staking | $6.28B | +3.30% | +12.01% | 2 |
| 12 | [WBTC](https://defillama.com/protocol/wbtc) | Bridge | $5.93B | +4.35% | +13.21% | 1 |
| 13 | [Coinbase Bridge](https://defillama.com/protocol/coinbase-bridge) | Bridge | $5.57B | +193.35% | +85.17% | 5 |
| 14 | [Hyperliquid Bridge](https://defillama.com/protocol/hyperliquid-bridge) | Bridge | $5.47B | +0.24% | +1.18% | 2 |
| 15 | [Ethena USDe](https://defillama.com/protocol/ethena-usde) | Basis Trading | $5.06B | +0.10% | +6.84% | 1 |
| 16 | [Gate](https://defillama.com/protocol/gate) | CEX | $4.83B | +2.12% | -0.43% | 176 |
| 17 | [Bitget](https://defillama.com/protocol/bitget) | CEX | $4.77B | +1.58% | -1.80% | 85 |
| 18 | [Sky Lending](https://defillama.com/protocol/sky-lending) | CDP | $4.40B | +1.03% | +3.90% | 1 |
| 19 | [Binance Bitcoin](https://defillama.com/protocol/binance-bitcoin) | Bridge | $3.43B | +4.21% | +13.12% | 1 |
| 20 | [EigenCloud](https://defillama.com/protocol/eigencloud) | Restaking | $3.39B | +3.31% | +11.59% | 1 |
| 21 | [Gemini](https://defillama.com/protocol/gemini) | CEX | $3.37B | +5.42% | +16.09% | 2 |
| 22 | [Bitstamp](https://defillama.com/protocol/bitstamp) | CEX | $3.25B | +5.71% | +12.22% | 25 |
| 23 | [ether.fi Stake](https://defillama.com/protocol/ether.fi-stake) | Liquid Staking | $3.19B | +3.28% | +12.21% | 6 |
| 24 | [HTX](https://defillama.com/protocol/htx) | CEX | $3.08B | +0.68% | +3.28% | 19 |
| 25 | [TENET](https://defillama.com/protocol/tenet) | Bridge | $3.07B | -0.67% | -3.52% | 1 |
<!-- TOP:END -->

## TVL by category

Top 20 categories. All categories are in [`data/categories.csv`](data/categories.csv).

<!-- CATEGORIES:START -->
| Category | Protocols | Total TVL | Share | Median TVL | Largest protocol |
|---|---:|---:|---:|---:|---|
| CEX | 66 | $193.92B | 50.08% | $66.81M | [Binance CEX](https://defillama.com/protocol/binance-cex) ($101.32B) |
| Lending | 132 | $40.29B | 10.41% | $5.64M | [Aave V3](https://defillama.com/protocol/aave-v3) ($13.20B) |
| Bridge | 70 | $40.28B | 10.40% | $19.40M | [LayerZero V2](https://defillama.com/protocol/layerzero-v2) ($7.16B) |
| Liquid Staking | 120 | $35.92B | 9.28% | $9.50M | [Lido Liquid Staking](https://defillama.com/protocol/lido-liquid-staking) ($15.54B) |
| Staking Pool | 14 | $10.21B | 2.64% | $15.15M | [SSV Network](https://defillama.com/protocol/ssv-network) ($8.62B) |
| Dexs | 278 | $9.73B | 2.51% | $2.31M | [Uniswap V3](https://defillama.com/protocol/uniswap-v3) ($1.14B) |
| Canonical Bridge | 50 | $9.47B | 2.45% | $16.75M | [Arbitrum Bridge](https://defillama.com/protocol/arbitrum-bridge) ($2.61B) |
| Risk Curators | 57 | $8.58B | 2.21% | $13.08M | [Sentora Curator](https://defillama.com/protocol/sentora-curator) ($2.69B) |
| Basis Trading | 27 | $7.66B | 1.98% | $26.27M | [Ethena USDe](https://defillama.com/protocol/ethena-usde) ($5.06B) |
| Onchain Capital Allocator | 45 | $6.82B | 1.76% | $19.07M | [Veda](https://defillama.com/protocol/veda) ($1.37B) |
| CDP | 37 | $5.82B | 1.50% | $2.79M | [Sky Lending](https://defillama.com/protocol/sky-lending) ($4.40B) |
| Restaking | 10 | $3.59B | 0.93% | $6.82M | [EigenCloud](https://defillama.com/protocol/eigencloud) ($3.39B) |
| Yield | 94 | $3.31B | 0.85% | $3.05M | [Spark Savings](https://defillama.com/protocol/spark-savings) ($1.39B) |
| RWA | 45 | $2.25B | 0.58% | $6.09M | [Huma](https://defillama.com/protocol/huma) ($417.49M) |
| Derivatives | 53 | $1.61B | 0.42% | $4.25M | [Jupiter Perpetual Exchange](https://defillama.com/protocol/jupiter-perpetual-exchange) ($569.72M) |
| Yield Aggregator | 39 | $932.37M | 0.24% | $4.37M | [CIAN Yield Layer](https://defillama.com/protocol/cian-yield-layer) ($279.93M) |
| Liquid Restaking | 12 | $596.40M | 0.15% | $9.13M | [Kelp](https://defillama.com/protocol/kelp) ($446.75M) |
| Privacy | 9 | $553.73M | 0.14% | $2.04M | [Tornado Cash](https://defillama.com/protocol/tornado-cash) ($369.13M) |
| Chain | 11 | $485.63M | 0.13% | $10.73M | [Fraxtal](https://defillama.com/protocol/fraxtal) ($170.54M) |
| CDP Manager | 2 | $460.47M | 0.12% | $230.23M | [Defi Saver Asset Management](https://defillama.com/protocol/defi-saver-asset-management) ($454.33M) |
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
