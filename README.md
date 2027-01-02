# DefiLlama Protocols by TVL

A public, machine-readable snapshot of DeFi protocols tracked by [DefiLlama](https://defillama.com/protocols), sorted by total value locked (TVL). Only protocols with **at least $500,000 TVL** are included in the main dataset.

Data comes from DefiLlama's public API and is refreshed by a scheduled GitHub Action. It can also be refreshed locally with the script in `scripts/`.

## Current snapshot

<!-- STATS:START -->
- **Snapshot (UTC):** 2027-01-02 13:36:07
- **Source:** [DefiLlama `/protocols`](https://api.llama.fi/protocols) — 9,423 protocols listed
- **Included:** 1,329 protocols with TVL ≥ $500,000 (8,094 excluded, of which 3,773 have zero or missing TVL)
- **Combined TVL:** $369.79B (excluding `CEX` entries: $186.24B)
- **Median TVL of included protocols:** $5.27M
- **Coverage:** 61 categories, 340 chains
- **Protocols with 24h fees / revenue data:** 720 / 699 (blank means not reported, not zero)
<!-- STATS:END -->

## Top protocols by TVL

Top 25 of the included protocols. The full, sorted list is in [`data/protocols.csv`](data/protocols.csv).

<!-- TOP:START -->
| # | Protocol | Category | TVL | 1d % | 7d % | Chains |
|---:|---|---|---:|---:|---:|---:|
| 1 | [Binance CEX](https://defillama.com/protocol/binance-cex) | CEX | $96.87B | -3.06% | -2.97% | 46 |
| 2 | [OKX](https://defillama.com/protocol/okx) | CEX | $24.02B | -2.98% | -4.21% | 28 |
| 3 | [Lido Liquid Staking](https://defillama.com/protocol/lido-liquid-staking) | Liquid Staking | $14.78B | -5.26% | -2.56% | 5 |
| 4 | [Aave V3](https://defillama.com/protocol/aave-v3) | Lending | $12.23B | -3.85% | -5.63% | 21 |
| 5 | [Bybit](https://defillama.com/protocol/bybit) | CEX | $11.92B | -2.29% | -5.80% | 43 |
| 6 | [Robinhood](https://defillama.com/protocol/robinhood) | CEX | $9.83B | -5.15% | -4.72% | 9 |
| 7 | [Bitfinex](https://defillama.com/protocol/bitfinex) | CEX | $9.54B | -4.89% | -3.53% | 24 |
| 8 | [Morpho Blue](https://defillama.com/protocol/morpho-blue) | Lending | $8.67B | -3.00% | -1.20% | 46 |
| 9 | [SSV Network](https://defillama.com/protocol/ssv-network) | Staking Pool | $8.12B | -5.04% | -3.24% | 1 |
| 10 | [LayerZero V2](https://defillama.com/protocol/layerzero-v2) | Bridge | $6.82B | -1.38% | -3.82% | 91 |
| 11 | [Binance staked ETH](https://defillama.com/protocol/binance-staked-eth) | Liquid Staking | $5.96B | -5.23% | -2.82% | 2 |
| 12 | [WBTC](https://defillama.com/protocol/wbtc) | Bridge | $5.55B | -4.70% | -4.56% | 1 |
| 13 | [Hyperliquid Bridge](https://defillama.com/protocol/hyperliquid-bridge) | Bridge | $5.41B | +0.08% | -1.23% | 2 |
| 14 | [Ethena USDe](https://defillama.com/protocol/ethena-usde) | Basis Trading | $5.07B | -0.19% | -0.02% | 1 |
| 15 | [Coinbase Bridge](https://defillama.com/protocol/coinbase-bridge) | Bridge | $4.99B | -5.01% | -8.51% | 5 |
| 16 | [Sky Lending](https://defillama.com/protocol/sky-lending) | CDP | $4.55B | -1.18% | -0.71% | 1 |
| 17 | [Gate](https://defillama.com/protocol/gate) | CEX | $4.51B | -3.39% | -4.97% | 176 |
| 18 | [Bitget](https://defillama.com/protocol/bitget) | CEX | $4.45B | -3.16% | -5.59% | 85 |
| 19 | [Binance Bitcoin](https://defillama.com/protocol/binance-bitcoin) | Bridge | $3.20B | -5.04% | -4.59% | 1 |
| 20 | [EigenCloud](https://defillama.com/protocol/eigencloud) | Restaking | $3.17B | -6.24% | -4.18% | 1 |
| 21 | [Gemini](https://defillama.com/protocol/gemini) | CEX | $3.17B | -4.83% | -3.93% | 2 |
| 22 | [ether.fi Stake](https://defillama.com/protocol/ether.fi-stake) | Liquid Staking | $3.07B | -5.00% | -1.47% | 6 |
| 23 | [HTX](https://defillama.com/protocol/htx) | CEX | $3.02B | -1.95% | -1.54% | 19 |
| 24 | [Bitstamp](https://defillama.com/protocol/bitstamp) | CEX | $2.98B | -5.33% | -6.75% | 25 |
| 25 | [SparkLend](https://defillama.com/protocol/sparklend) | Lending | $2.95B | -4.38% | -0.41% | 2 |
<!-- TOP:END -->

## TVL by category

Top 20 categories. All categories are in [`data/categories.csv`](data/categories.csv).

<!-- CATEGORIES:START -->
| Category | Protocols | Total TVL | Share | Median TVL | Largest protocol |
|---|---:|---:|---:|---:|---|
| CEX | 64 | $183.55B | 49.64% | $61.14M | [Binance CEX](https://defillama.com/protocol/binance-cex) ($96.87B) |
| Lending | 128 | $38.45B | 10.40% | $5.48M | [Aave V3](https://defillama.com/protocol/aave-v3) ($12.23B) |
| Bridge | 69 | $37.88B | 10.24% | $18.69M | [LayerZero V2](https://defillama.com/protocol/layerzero-v2) ($6.82B) |
| Liquid Staking | 117 | $34.12B | 9.23% | $10.31M | [Lido Liquid Staking](https://defillama.com/protocol/lido-liquid-staking) ($14.78B) |
| Staking Pool | 13 | $9.74B | 2.63% | $15.26M | [SSV Network](https://defillama.com/protocol/ssv-network) ($8.12B) |
| Dexs | 264 | $9.22B | 2.49% | $2.30M | [Uniswap V3](https://defillama.com/protocol/uniswap-v3) ($1.11B) |
| Canonical Bridge | 50 | $8.83B | 2.39% | $14.15M | [Arbitrum Bridge](https://defillama.com/protocol/arbitrum-bridge) ($2.45B) |
| Risk Curators | 57 | $8.48B | 2.29% | $12.62M | [Sentora Curator](https://defillama.com/protocol/sentora-curator) ($2.70B) |
| Onchain Capital Allocator | 46 | $8.03B | 2.17% | $18.69M | [Spark Liquidity Layer](https://defillama.com/protocol/spark-liquidity-layer) ($1.40B) |
| Basis Trading | 27 | $7.63B | 2.06% | $26.21M | [Ethena USDe](https://defillama.com/protocol/ethena-usde) ($5.07B) |
| CDP | 37 | $5.93B | 1.60% | $2.59M | [Sky Lending](https://defillama.com/protocol/sky-lending) ($4.55B) |
| Yield | 94 | $3.44B | 0.93% | $2.67M | [Spark Savings](https://defillama.com/protocol/spark-savings) ($1.58B) |
| Restaking | 10 | $3.35B | 0.91% | $8.04M | [EigenCloud](https://defillama.com/protocol/eigencloud) ($3.17B) |
| RWA | 45 | $2.26B | 0.61% | $6.17M | [Huma](https://defillama.com/protocol/huma) ($417.18M) |
| Derivatives | 52 | $1.56B | 0.42% | $4.39M | [Jupiter Perpetual Exchange](https://defillama.com/protocol/jupiter-perpetual-exchange) ($536.96M) |
| Yield Aggregator | 37 | $922.86M | 0.25% | $5.28M | [CIAN Yield Layer](https://defillama.com/protocol/cian-yield-layer) ($281.51M) |
| Liquid Restaking | 12 | $559.80M | 0.15% | $8.69M | [Kelp](https://defillama.com/protocol/kelp) ($418.04M) |
| Privacy | 9 | $525.34M | 0.14% | $2.29M | [Tornado Cash](https://defillama.com/protocol/tornado-cash) ($343.05M) |
| Chain | 11 | $450.65M | 0.12% | $9.65M | [Fraxtal](https://defillama.com/protocol/fraxtal) ($164.82M) |
| CDP Manager | 2 | $437.46M | 0.12% | $218.73M | [Defi Saver Asset Management](https://defillama.com/protocol/defi-saver-asset-management) ($431.65M) |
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
