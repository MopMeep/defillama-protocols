# DefiLlama Protocols by TVL

A public, machine-readable snapshot of DeFi protocols tracked by [DefiLlama](https://defillama.com/protocols), sorted by total value locked (TVL). Only protocols with **at least $500,000 TVL** are included in the main dataset.

Data comes from DefiLlama's public API and is refreshed by a scheduled GitHub Action. It can also be refreshed locally with the script in `scripts/`.

## Current snapshot

<!-- STATS:START -->
- **Snapshot (UTC):** 2026-12-30 14:13:49
- **Source:** [DefiLlama `/protocols`](https://api.llama.fi/protocols) — 9,400 protocols listed
- **Included:** 1,346 protocols with TVL ≥ $500,000 (8,054 excluded, of which 3,750 have zero or missing TVL)
- **Combined TVL:** $379.97B (excluding `CEX` entries: $190.87B)
- **Median TVL of included protocols:** $5.33M
- **Coverage:** 61 categories, 342 chains
- **Protocols with 24h fees / revenue data:** 734 / 712 (blank means not reported, not zero)
<!-- STATS:END -->

## Top protocols by TVL

Top 25 of the included protocols. The full, sorted list is in [`data/protocols.csv`](data/protocols.csv).

<!-- TOP:START -->
| # | Protocol | Category | TVL | 1d % | 7d % | Chains |
|---:|---|---|---:|---:|---:|---:|
| 1 | [Binance CEX](https://defillama.com/protocol/binance-cex) | CEX | $99.37B | +0.91% | +1.77% | 46 |
| 2 | [OKX](https://defillama.com/protocol/okx) | CEX | $24.74B | +0.89% | +0.14% | 28 |
| 3 | [Lido Liquid Staking](https://defillama.com/protocol/lido-liquid-staking) | Liquid Staking | $15.27B | +2.08% | +4.46% | 5 |
| 4 | [Aave V3](https://defillama.com/protocol/aave-v3) | Lending | $12.93B | +1.64% | +3.35% | 21 |
| 5 | [Bybit](https://defillama.com/protocol/bybit) | CEX | $12.50B | +0.35% | +0.11% | 43 |
| 6 | [Robinhood](https://defillama.com/protocol/robinhood) | CEX | $10.24B | +1.14% | +3.11% | 9 |
| 7 | [Bitfinex](https://defillama.com/protocol/bitfinex) | CEX | $9.86B | +1.49% | +1.15% | 24 |
| 8 | [Morpho Blue](https://defillama.com/protocol/morpho-blue) | Lending | $8.82B | +0.88% | +2.38% | 46 |
| 9 | [SSV Network](https://defillama.com/protocol/ssv-network) | Staking Pool | $8.38B | -0.53% | +3.13% | 1 |
| 10 | [LayerZero V2](https://defillama.com/protocol/layerzero-v2) | Bridge | $6.98B | +0.58% | -1.47% | 91 |
| 11 | [Binance staked ETH](https://defillama.com/protocol/binance-staked-eth) | Liquid Staking | $6.15B | +2.02% | +4.06% | 2 |
| 12 | [WBTC](https://defillama.com/protocol/wbtc) | Bridge | $5.73B | +0.66% | +3.12% | 1 |
| 13 | [Hyperliquid Bridge](https://defillama.com/protocol/hyperliquid-bridge) | Bridge | $5.43B | -0.14% | -1.30% | 2 |
| 14 | [Coinbase Bridge](https://defillama.com/protocol/coinbase-bridge) | Bridge | $5.29B | +1.02% | +185.05% | 5 |
| 15 | [Ethena USDe](https://defillama.com/protocol/ethena-usde) | Basis Trading | $5.08B | +0.11% | +1.48% | 1 |
| 16 | [Gate](https://defillama.com/protocol/gate) | CEX | $4.63B | +0.00% | -0.38% | 176 |
| 17 | [Bitget](https://defillama.com/protocol/bitget) | CEX | $4.61B | +0.65% | +2.74% | 85 |
| 18 | [Sky Lending](https://defillama.com/protocol/sky-lending) | CDP | $4.42B | -2.59% | +1.10% | 1 |
| 19 | [EigenCloud](https://defillama.com/protocol/eigencloud) | Restaking | $3.33B | +2.48% | +4.51% | 1 |
| 20 | [Binance Bitcoin](https://defillama.com/protocol/binance-bitcoin) | Bridge | $3.32B | +0.60% | +2.73% | 1 |
| 21 | [Gemini](https://defillama.com/protocol/gemini) | CEX | $3.26B | +0.99% | +4.49% | 2 |
| 22 | [ether.fi Stake](https://defillama.com/protocol/ether.fi-stake) | Liquid Staking | $3.15B | +1.73% | +4.96% | 6 |
| 23 | [HTX](https://defillama.com/protocol/htx) | CEX | $3.06B | +0.20% | +1.20% | 19 |
| 24 | [Bitstamp](https://defillama.com/protocol/bitstamp) | CEX | $3.05B | +0.01% | +2.68% | 25 |
| 25 | [SparkLend](https://defillama.com/protocol/sparklend) | Lending | $2.97B | +2.07% | +4.48% | 2 |
<!-- TOP:END -->

## TVL by category

Top 20 categories. All categories are in [`data/categories.csv`](data/categories.csv).

<!-- CATEGORIES:START -->
| Category | Protocols | Total TVL | Share | Median TVL | Largest protocol |
|---|---:|---:|---:|---:|---|
| CEX | 65 | $189.10B | 49.77% | $68.74M | [Binance CEX](https://defillama.com/protocol/binance-cex) ($99.37B) |
| Lending | 130 | $39.52B | 10.40% | $5.66M | [Aave V3](https://defillama.com/protocol/aave-v3) ($12.93B) |
| Bridge | 70 | $39.16B | 10.31% | $19.21M | [LayerZero V2](https://defillama.com/protocol/layerzero-v2) ($6.98B) |
| Liquid Staking | 120 | $35.16B | 9.25% | $7.99M | [Lido Liquid Staking](https://defillama.com/protocol/lido-liquid-staking) ($15.27B) |
| Staking Pool | 13 | $9.99B | 2.63% | $16.02M | [SSV Network](https://defillama.com/protocol/ssv-network) ($8.38B) |
| Dexs | 273 | $9.50B | 2.50% | $2.24M | [Uniswap V3](https://defillama.com/protocol/uniswap-v3) ($1.13B) |
| Canonical Bridge | 49 | $9.21B | 2.42% | $17.20M | [Arbitrum Bridge](https://defillama.com/protocol/arbitrum-bridge) ($2.53B) |
| Risk Curators | 57 | $8.51B | 2.24% | $12.82M | [Sentora Curator](https://defillama.com/protocol/sentora-curator) ($2.69B) |
| Onchain Capital Allocator | 46 | $7.87B | 2.07% | $18.53M | [Spark Liquidity Layer](https://defillama.com/protocol/spark-liquidity-layer) ($1.36B) |
| Basis Trading | 27 | $7.66B | 2.01% | $26.24M | [Ethena USDe](https://defillama.com/protocol/ethena-usde) ($5.08B) |
| CDP | 37 | $5.82B | 1.53% | $2.69M | [Sky Lending](https://defillama.com/protocol/sky-lending) ($4.42B) |
| Restaking | 10 | $3.51B | 0.92% | $7.53M | [EigenCloud](https://defillama.com/protocol/eigencloud) ($3.33B) |
| Yield | 94 | $3.47B | 0.91% | $2.94M | [Spark Savings](https://defillama.com/protocol/spark-savings) ($1.56B) |
| RWA | 45 | $2.24B | 0.59% | $6.35M | [Huma](https://defillama.com/protocol/huma) ($416.88M) |
| Derivatives | 52 | $1.59B | 0.42% | $4.46M | [Jupiter Perpetual Exchange](https://defillama.com/protocol/jupiter-perpetual-exchange) ($555.08M) |
| Yield Aggregator | 38 | $920.53M | 0.24% | $4.77M | [CIAN Yield Layer](https://defillama.com/protocol/cian-yield-layer) ($284.50M) |
| Liquid Restaking | 12 | $579.30M | 0.15% | $8.90M | [Kelp](https://defillama.com/protocol/kelp) ($433.89M) |
| Privacy | 9 | $543.61M | 0.14% | $2.12M | [Tornado Cash](https://defillama.com/protocol/tornado-cash) ($356.38M) |
| Chain | 11 | $466.92M | 0.12% | $10.40M | [Fraxtal](https://defillama.com/protocol/fraxtal) ($166.16M) |
| CDP Manager | 2 | $449.89M | 0.12% | $224.95M | [Defi Saver Asset Management](https://defillama.com/protocol/defi-saver-asset-management) ($443.87M) |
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
