# DefiLlama Protocols by TVL

A public, machine-readable snapshot of DeFi protocols tracked by [DefiLlama](https://defillama.com/protocols), sorted by total value locked (TVL). Only protocols with **at least $500,000 TVL** are included in the main dataset.

Data comes from DefiLlama's public API and is refreshed by a scheduled GitHub Action. It can also be refreshed locally with the script in `scripts/`.

## Current snapshot

<!-- STATS:START -->
- **Snapshot (UTC):** 2026-12-28 16:29:22
- **Source:** [DefiLlama `/protocols`](https://api.llama.fi/protocols) — 9,370 protocols listed
- **Included:** 1,349 protocols with TVL ≥ $500,000 (8,021 excluded, of which 3,726 have zero or missing TVL)
- **Combined TVL:** $377.02B (excluding `CEX` entries: $189.28B)
- **Median TVL of included protocols:** $5.19M
- **Coverage:** 61 categories, 339 chains
- **Protocols with 24h fees / revenue data:** 737 / 714 (blank means not reported, not zero)
<!-- STATS:END -->

## Top protocols by TVL

Top 25 of the included protocols. The full, sorted list is in [`data/protocols.csv`](data/protocols.csv).

<!-- TOP:START -->
| # | Protocol | Category | TVL | 1d % | 7d % | Chains |
|---:|---|---|---:|---:|---:|---:|
| 1 | [Binance CEX](https://defillama.com/protocol/binance-cex) | CEX | $98.53B | -1.73% | +2.92% | 46 |
| 2 | [OKX](https://defillama.com/protocol/okx) | CEX | $24.73B | -1.48% | +1.92% | 28 |
| 3 | [Lido Liquid Staking](https://defillama.com/protocol/lido-liquid-staking) | Liquid Staking | $14.91B | -2.76% | +4.73% | 5 |
| 4 | [Aave V3](https://defillama.com/protocol/aave-v3) | Lending | $12.73B | -2.77% | +4.27% | 21 |
| 5 | [Bybit](https://defillama.com/protocol/bybit) | CEX | $12.51B | -1.52% | +1.62% | 43 |
| 6 | [Robinhood](https://defillama.com/protocol/robinhood) | CEX | $10.17B | -2.78% | +6.26% | 9 |
| 7 | [Bitfinex](https://defillama.com/protocol/bitfinex) | CEX | $9.81B | -1.79% | +5.81% | 24 |
| 8 | [Morpho Blue](https://defillama.com/protocol/morpho-blue) | Lending | $8.73B | -1.42% | +2.63% | 46 |
| 9 | [SSV Network](https://defillama.com/protocol/ssv-network) | Staking Pool | $8.22B | -3.86% | +2.95% | 1 |
| 10 | [LayerZero V2](https://defillama.com/protocol/layerzero-v2) | Bridge | $6.96B | -1.53% | -0.43% | 91 |
| 11 | [Binance staked ETH](https://defillama.com/protocol/binance-staked-eth) | Liquid Staking | $6.01B | -3.38% | +4.48% | 2 |
| 12 | [WBTC](https://defillama.com/protocol/wbtc) | Bridge | $5.74B | -2.12% | +8.17% | 1 |
| 13 | [Hyperliquid Bridge](https://defillama.com/protocol/hyperliquid-bridge) | Bridge | $5.45B | -0.02% | -0.01% | 2 |
| 14 | [Coinbase Bridge](https://defillama.com/protocol/coinbase-bridge) | Bridge | $5.29B | -3.86% | +197.72% | 5 |
| 15 | [Ethena USDe](https://defillama.com/protocol/ethena-usde) | Basis Trading | $5.07B | -0.13% | +2.85% | 1 |
| 16 | [Bitget](https://defillama.com/protocol/bitget) | CEX | $4.62B | -2.08% | +1.77% | 85 |
| 17 | [Gate](https://defillama.com/protocol/gate) | CEX | $4.58B | -3.56% | +0.30% | 176 |
| 18 | [Sky Lending](https://defillama.com/protocol/sky-lending) | CDP | $4.53B | -1.51% | +5.43% | 1 |
| 19 | [Binance Bitcoin](https://defillama.com/protocol/binance-bitcoin) | Bridge | $3.32B | -2.28% | +8.16% | 1 |
| 20 | [Gemini](https://defillama.com/protocol/gemini) | CEX | $3.25B | -2.52% | +11.87% | 2 |
| 21 | [EigenCloud](https://defillama.com/protocol/eigencloud) | Restaking | $3.24B | -3.31% | +4.48% | 1 |
| 22 | [Bitstamp](https://defillama.com/protocol/bitstamp) | CEX | $3.07B | -4.34% | +3.78% | 25 |
| 23 | [ether.fi Stake](https://defillama.com/protocol/ether.fi-stake) | Liquid Staking | $3.05B | -3.16% | +4.80% | 6 |
| 24 | [HTX](https://defillama.com/protocol/htx) | CEX | $3.03B | -1.56% | +1.87% | 19 |
| 25 | [TENET](https://defillama.com/protocol/tenet) | Bridge | $2.93B | -1.91% | -6.57% | 1 |
<!-- TOP:END -->

## TVL by category

Top 20 categories. All categories are in [`data/categories.csv`](data/categories.csv).

<!-- CATEGORIES:START -->
| Category | Protocols | Total TVL | Share | Median TVL | Largest protocol |
|---|---:|---:|---:|---:|---|
| CEX | 66 | $187.74B | 49.80% | $60.15M | [Binance CEX](https://defillama.com/protocol/binance-cex) ($98.53B) |
| Lending | 132 | $39.12B | 10.38% | $5.54M | [Aave V3](https://defillama.com/protocol/aave-v3) ($12.73B) |
| Bridge | 71 | $39.09B | 10.37% | $18.85M | [LayerZero V2](https://defillama.com/protocol/layerzero-v2) ($6.96B) |
| Liquid Staking | 118 | $34.51B | 9.15% | $9.95M | [Lido Liquid Staking](https://defillama.com/protocol/lido-liquid-staking) ($14.91B) |
| Staking Pool | 13 | $9.78B | 2.59% | $15.82M | [SSV Network](https://defillama.com/protocol/ssv-network) ($8.22B) |
| Dexs | 273 | $9.42B | 2.50% | $2.24M | [Uniswap V3](https://defillama.com/protocol/uniswap-v3) ($1.13B) |
| Canonical Bridge | 49 | $9.14B | 2.42% | $16.80M | [Arbitrum Bridge](https://defillama.com/protocol/arbitrum-bridge) ($2.50B) |
| Risk Curators | 57 | $8.55B | 2.27% | $12.80M | [Sentora Curator](https://defillama.com/protocol/sentora-curator) ($2.68B) |
| Onchain Capital Allocator | 46 | $7.73B | 2.05% | $18.88M | [Veda](https://defillama.com/protocol/veda) ($1.32B) |
| Basis Trading | 27 | $7.64B | 2.03% | $26.23M | [Ethena USDe](https://defillama.com/protocol/ethena-usde) ($5.07B) |
| CDP | 37 | $5.94B | 1.58% | $2.64M | [Sky Lending](https://defillama.com/protocol/sky-lending) ($4.53B) |
| Yield | 94 | $3.47B | 0.92% | $2.90M | [Spark Savings](https://defillama.com/protocol/spark-savings) ($1.58B) |
| Restaking | 10 | $3.42B | 0.91% | $6.73M | [EigenCloud](https://defillama.com/protocol/eigencloud) ($3.24B) |
| RWA | 45 | $2.26B | 0.60% | $6.16M | [Huma](https://defillama.com/protocol/huma) ($428.16M) |
| Derivatives | 52 | $1.59B | 0.42% | $4.35M | [Jupiter Perpetual Exchange](https://defillama.com/protocol/jupiter-perpetual-exchange) ($546.65M) |
| Yield Aggregator | 38 | $922.86M | 0.24% | $4.75M | [CIAN Yield Layer](https://defillama.com/protocol/cian-yield-layer) ($283.25M) |
| Liquid Restaking | 12 | $562.97M | 0.15% | $8.70M | [Kelp](https://defillama.com/protocol/kelp) ($420.03M) |
| Privacy | 9 | $541.39M | 0.14% | $1.82M | [Tornado Cash](https://defillama.com/protocol/tornado-cash) ($355.33M) |
| Chain | 11 | $472.39M | 0.13% | $9.85M | [Fraxtal](https://defillama.com/protocol/fraxtal) ($174.71M) |
| CDP Manager | 2 | $442.24M | 0.12% | $221.12M | [Defi Saver Asset Management](https://defillama.com/protocol/defi-saver-asset-management) ($436.36M) |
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
