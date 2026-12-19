#!/usr/bin/env python3
"""Refresh the DefiLlama protocol dataset.

Fetches every protocol listed by DefiLlama, keeps those at or above a TVL
threshold, sorts them by TVL (descending) and writes CSV/JSON files plus
category aggregates. When a fee/revenue payload is available it is joined in
by slug (falling back to DefiLlama's protocol id).

Only the Python standard library is required (Python 3.10+).
"""

from __future__ import annotations

import argparse
import csv
import gzip
import json
import math
import statistics
import sys
import time
import urllib.error
import urllib.request
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from urllib.parse import quote

API_BASE = "https://api.llama.fi"
PROTOCOLS_URL = f"{API_BASE}/protocols"
FEES_URL_TEMPLATE = (
    f"{API_BASE}/overview/fees"
    "?excludeTotalDataChart=true&excludeTotalDataChartBreakdown=true&dataType={data_type}"
)
DEFILLAMA_PROTOCOL_URL = "https://defillama.com/protocol/{slug}"
USER_AGENT = "MopMeep/defillama-protocols (+https://github.com/MopMeep/defillama-protocols)"
DEFAULT_MIN_TVL = 500_000

# (key in the DefiLlama fees payload, key in our flattened record suffix)
METRIC_FIELDS = (
    ("total24h", "24h"),
    ("total7d", "7d"),
    ("total30d", "30d"),
    ("total1y", "1y"),
    ("annualized1y", "annualized_1y"),
)
METRIC_COLUMNS = [
    f"{prefix}_{suffix}_usd" for prefix in ("fees", "revenue") for _, suffix in METRIC_FIELDS
]

CSV_COLUMNS = [
    "rank",
    "name",
    "slug",
    "category",
    "tvl_usd",
    "change_1h_pct",
    "change_1d_pct",
    "change_7d_pct",
    "mcap_usd",
    "chain_count",
    "chains",
    "parent",
    "url",
    "twitter",
    "description",
    "symbol",
    "gecko_id",
    "audits",
    "listed_at",
    "defillama_url",
    *METRIC_COLUMNS,
]

CATEGORY_COLUMNS = [
    "category",
    "protocol_count",
    "total_tvl_usd",
    "share_of_total_tvl_pct",
    "median_tvl_usd",
    "top_protocol",
    "top_protocol_slug",
    "top_protocol_tvl_usd",
]

# ---------------------------------------------------------------------------
# Small helpers
# ---------------------------------------------------------------------------


def as_float(value: Any) -> float | None:
    """Return a finite float or None. Booleans and strings are not numbers."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return None
    number = float(value)
    return number if math.isfinite(number) else None


def as_int(value: Any) -> int | None:
    if isinstance(value, bool):
        return None
    if isinstance(value, (int, float)) and math.isfinite(value):
        return int(value)
    if isinstance(value, str):
        try:
            return int(float(value))
        except ValueError:
            return None
    return None


def clean_text(value: Any) -> str | None:
    """Collapse whitespace; return None for empty/non-string values."""
    if value is None:
        return None
    if not isinstance(value, str):
        value = str(value)
    value = " ".join(value.split())
    return value or None


def parent_slug(raw: Any) -> str | None:
    value = clean_text(raw)
    if value is None:
        return None
    if value.startswith("parent#"):
        value = value[len("parent#") :]
    return value or None


def iso_date(epoch: Any) -> str | None:
    value = as_int(epoch)
    if value is None or value <= 0:
        return None
    return datetime.fromtimestamp(value, tz=timezone.utc).date().isoformat()


# ---------------------------------------------------------------------------
# Network
# ---------------------------------------------------------------------------


def fetch_json(url: str, *, retries: int = 4, timeout: float = 120.0) -> Any:
    """GET a JSON document with retries and gzip support."""
    last_error: Exception | None = None
    for attempt in range(1, retries + 1):
        request = urllib.request.Request(
            url,
            headers={
                "User-Agent": USER_AGENT,
                "Accept": "application/json",
                "Accept-Encoding": "gzip",
            },
        )
        try:
            with urllib.request.urlopen(request, timeout=timeout) as response:
                body = response.read()
                if response.headers.get("Content-Encoding", "").lower() == "gzip":
                    body = gzip.decompress(body)
                return json.loads(body)
        except (urllib.error.URLError, TimeoutError, OSError, ValueError) as error:
            last_error = error
            if attempt == retries:
                break
            delay = min(2**attempt, 20)
            print(
                f"  ! {url} attempt {attempt}/{retries} failed ({error}); retrying in {delay}s",
                file=sys.stderr,
            )
            time.sleep(delay)
    raise SystemExit(f"error: failed to fetch {url}: {last_error}")


def build_metric_lookup(payload: Any) -> tuple[dict[str, dict[str, float | None]], dict[str, dict[str, float | None]]]:
    """Index a /overview/fees payload by slug and by DefiLlama protocol id."""
    protocols = payload.get("protocols") if isinstance(payload, dict) else None
    if not isinstance(protocols, list):
        raise SystemExit("error: unexpected fees payload (missing 'protocols' list)")
    by_slug: dict[str, dict[str, float | None]] = {}
    by_id: dict[str, dict[str, float | None]] = {}
    for entry in protocols:
        if not isinstance(entry, dict):
            continue
        values = {target: as_float(entry.get(source)) for source, target in METRIC_FIELDS}
        if all(value is None for value in values.values()):
            continue
        slug = clean_text(entry.get("slug"))
        if slug:
            by_slug[slug] = values
        entry_id = entry.get("defillamaId")
        if entry_id is not None and clean_text(entry_id):
            by_id[str(entry_id)] = values
    return by_slug, by_id


def lookup_metric(
    by_slug: dict[str, dict[str, float | None]],
    by_id: dict[str, dict[str, float | None]],
    slug: str,
    raw_id: Any,
) -> dict[str, float | None] | None:
    values = by_slug.get(slug)
    if values is None and raw_id is not None:
        values = by_id.get(str(raw_id))
    return values


# ---------------------------------------------------------------------------
# Dataset building
# ---------------------------------------------------------------------------


def build_record(
    raw: dict[str, Any],
    rank: int,
    fees_lookup: tuple[dict, dict] | None,
    revenue_lookup: tuple[dict, dict] | None,
) -> dict[str, Any]:
    slug = clean_text(raw.get("slug")) or ""
    chains = [clean_text(chain) for chain in (raw.get("chains") or []) if clean_text(chain)]
    chains = sorted(set(chains), key=str.lower)
    chain_tvls = raw.get("chainTvls") if isinstance(raw.get("chainTvls"), dict) else {}
    category = clean_text(raw.get("category"))

    record: dict[str, Any] = {
        "rank": rank,
        "name": clean_text(raw.get("name")) or slug,
        "slug": slug,
        "category": category,
        "tvl_usd": as_float(raw.get("tvl")),
        "change_1h_pct": as_float(raw.get("change_1h")),
        "change_1d_pct": as_float(raw.get("change_1d")),
        "change_7d_pct": as_float(raw.get("change_7d")),
        "mcap_usd": as_float(raw.get("mcap")),
        "chain_count": len(chains),
        "chains": chains,
        "parent": parent_slug(raw.get("parentProtocol")),
        "url": clean_text(raw.get("url")),
        "twitter": clean_text(raw.get("twitter")),
        "description": clean_text(raw.get("description")),
        "symbol": clean_text(raw.get("symbol")),
        "gecko_id": clean_text(raw.get("gecko_id")),
        "cmc_id": clean_text(raw.get("cmcId")),
        "audits": as_int(raw.get("audits")),
        "listed_at": iso_date(raw.get("listedAt")),
        "defillama_url": DEFILLAMA_PROTOCOL_URL.format(slug=quote(slug, safe="")),
    }

    raw_id = raw.get("id")
    for prefix, lookup in (("fees", fees_lookup), ("revenue", revenue_lookup)):
        values = lookup_metric(*lookup, slug=slug, raw_id=raw_id) if lookup else None
        for _, suffix in METRIC_FIELDS:
            record[f"{prefix}_{suffix}_usd"] = None if values is None else values.get(suffix)

    record["chain_tvls"] = chain_tvls
    return record


def build_categories(records: list[dict[str, Any]]) -> list[dict[str, Any]]:
    groups: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for record in records:
        groups[record["category"] or "Uncategorized"].append(record)

    total_tvl = sum(record["tvl_usd"] or 0.0 for record in records)
    rows: list[dict[str, Any]] = []
    for category, items in groups.items():
        category_tvl = sum(item["tvl_usd"] or 0.0 for item in items)
        top = max(items, key=lambda item: (item["tvl_usd"] or 0.0, item["name"]))
        rows.append(
            {
                "category": category,
                "protocol_count": len(items),
                "total_tvl_usd": category_tvl,
                "share_of_total_tvl_pct": (category_tvl / total_tvl * 100.0) if total_tvl else 0.0,
                "median_tvl_usd": statistics.median(item["tvl_usd"] or 0.0 for item in items),
                "top_protocol": top["name"],
                "top_protocol_slug": top["slug"],
                "top_protocol_tvl_usd": top["tvl_usd"] or 0.0,
            }
        )
    rows.sort(key=lambda row: (-row["total_tvl_usd"], row["category"].lower()))
    return rows


def money(value: float | None) -> str:
    return "" if value is None else f"{value:.2f}"


def pct(value: float | None, digits: int = 4) -> str:
    return "" if value is None else f"{value:.{digits}f}"


def int_or_blank(value: int | None) -> str | int:
    return "" if value is None else value


def record_to_csv_row(record: dict[str, Any]) -> dict[str, Any]:
    row: dict[str, Any] = {
        "rank": record["rank"],
        "name": record["name"],
        "slug": record["slug"],
        "category": record["category"] or "",
        "tvl_usd": money(record["tvl_usd"]),
        "change_1h_pct": pct(record["change_1h_pct"]),
        "change_1d_pct": pct(record["change_1d_pct"]),
        "change_7d_pct": pct(record["change_7d_pct"]),
        "mcap_usd": money(record["mcap_usd"]),
        "chain_count": record["chain_count"],
        "chains": ",".join(record["chains"]),
        "parent": record["parent"] or "",
        "url": record["url"] or "",
        "twitter": record["twitter"] or "",
        "description": record["description"] or "",
        "symbol": record["symbol"] or "",
        "gecko_id": record["gecko_id"] or "",
        "audits": int_or_blank(record["audits"]),
        "listed_at": record["listed_at"] or "",
        "defillama_url": record["defillama_url"],
    }
    for column in METRIC_COLUMNS:
        row[column] = money(record[column])
    return row


def category_to_csv_row(row: dict[str, Any]) -> dict[str, Any]:
    return {
        "category": row["category"],
        "protocol_count": row["protocol_count"],
        "total_tvl_usd": money(row["total_tvl_usd"]),
        "share_of_total_tvl_pct": f"{row['share_of_total_tvl_pct']:.2f}",
        "median_tvl_usd": money(row["median_tvl_usd"]),
        "top_protocol": row["top_protocol"],
        "top_protocol_slug": row["top_protocol_slug"],
        "top_protocol_tvl_usd": money(row["top_protocol_tvl_usd"]),
    }


def write_csv(path: Path, columns: list[str], rows: list[dict[str, Any]]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=columns, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


# ---------------------------------------------------------------------------
# README rendering
# ---------------------------------------------------------------------------


def md_escape(text: Any) -> str:
    return str(text).replace("\\", "\\\\").replace("|", "\\|")


def fmt_usd_short(value: float | None) -> str:
    if value is None:
        return "–"
    number = float(value)
    sign = "-" if number < 0 else ""
    number = abs(number)
    for suffix, scale in (("T", 1e12), ("B", 1e9), ("M", 1e6), ("K", 1e3)):
        if number >= scale:
            return f"{sign}${number / scale:.2f}{suffix}"
    return f"{sign}${number:,.0f}"


def fmt_pct_short(value: float | None) -> str:
    return "–" if value is None else f"{value:+.2f}%"


def render_stats(snapshot: dict[str, Any]) -> str:
    generated = snapshot["generated_at"].replace("T", " ").rstrip("Z")
    min_tvl = snapshot["min_tvl_usd"]
    lines = [
        f"- **Snapshot (UTC):** {generated}",
        f"- **Source:** [DefiLlama `/protocols`]({snapshot['source_url']}) — "
        f"{snapshot['protocols_listed_by_source']:,} protocols listed",
        f"- **Included:** {snapshot['protocols_included']:,} protocols with TVL ≥ "
        f"${min_tvl:,.0f} ({snapshot['protocols_excluded']:,} excluded, of which "
        f"{snapshot['protocols_with_zero_or_missing_tvl']:,} have zero or missing TVL)",
        f"- **Combined TVL:** {fmt_usd_short(snapshot['total_tvl_usd'])} "
        f"(excluding `CEX` entries: {fmt_usd_short(snapshot['total_tvl_excluding_cex_usd'])})",
        f"- **Median TVL of included protocols:** {fmt_usd_short(snapshot['median_tvl_usd'])}",
        f"- **Coverage:** {snapshot['categories']:,} categories, {snapshot['chains']:,} chains",
        f"- **Protocols with 24h fees / revenue data:** {snapshot['protocols_with_fees_data']:,} / "
        f"{snapshot['protocols_with_revenue_data']:,} (blank means not reported, not zero)",
    ]
    return "\n".join(lines)


def render_top_table(records: list[dict[str, Any]], limit: int) -> str:
    lines = [
        "| # | Protocol | Category | TVL | 1d % | 7d % | Chains |",
        "|---:|---|---|---:|---:|---:|---:|",
    ]
    for record in records[:limit]:
        name = md_escape(record["name"])
        lines.append(
            f"| {record['rank']} | [{name}]({record['defillama_url']}) | "
            f"{md_escape(record['category'] or '—')} | {fmt_usd_short(record['tvl_usd'])} | "
            f"{fmt_pct_short(record['change_1d_pct'])} | {fmt_pct_short(record['change_7d_pct'])} | "
            f"{record['chain_count']} |"
        )
    return "\n".join(lines)


def render_category_table(rows: list[dict[str, Any]], limit: int) -> str:
    lines = [
        "| Category | Protocols | Total TVL | Share | Median TVL | Largest protocol |",
        "|---|---:|---:|---:|---:|---|",
    ]
    for row in rows[:limit]:
        top = (
            f"[{md_escape(row['top_protocol'])}]"
            f"(https://defillama.com/protocol/{quote(row['top_protocol_slug'], safe='')}) "
            f"({fmt_usd_short(row['top_protocol_tvl_usd'])})"
        )
        lines.append(
            f"| {md_escape(row['category'])} | {row['protocol_count']:,} | "
            f"{fmt_usd_short(row['total_tvl_usd'])} | {row['share_of_total_tvl_pct']:.2f}% | "
            f"{fmt_usd_short(row['median_tvl_usd'])} | {top} |"
        )
    return "\n".join(lines)


def update_readme(path: Path, sections: dict[str, str]) -> bool:
    """Replace the content between <!-- NAME:START --> / <!-- NAME:END --> markers."""
    if not path.is_file():
        print(f"  ! {path} not found; skipping README update (use --no-readme to silence)", file=sys.stderr)
        return False
    text = path.read_text(encoding="utf-8")
    for key, body in sections.items():
        start_marker, end_marker = f"<!-- {key}:START -->", f"<!-- {key}:END -->"
        start = text.find(start_marker)
        end = text.find(end_marker)
        if start == -1 or end == -1 or end < start:
            print(f"  ! README markers for {key} not found; skipping that section", file=sys.stderr)
            continue
        text = text[: start + len(start_marker)] + "\n" + body.strip() + "\n" + text[end:]
    path.write_text(text, encoding="utf-8")
    return True


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Fetch DefiLlama protocols, filter by TVL, sort and write CSV/JSON files."
    )
    parser.add_argument(
        "--min-tvl",
        type=float,
        default=DEFAULT_MIN_TVL,
        help=f"minimum TVL in USD to include a protocol (default: {DEFAULT_MIN_TVL:,.0f}; use 0 for all)",
    )
    parser.add_argument("--output-dir", type=Path, default=Path("data"), help="directory for generated data files")
    parser.add_argument("--readme", type=Path, default=Path("README.md"), help="README file whose marker sections are refreshed")
    parser.add_argument("--no-readme", action="store_true", help="do not touch the README")
    parser.add_argument("--top", type=int, default=25, help="number of protocols in the README top table (default: 25)")
    parser.add_argument("--categories", type=int, default=20, help="number of categories in the README category table (default: 20)")
    parser.add_argument("--skip-fees", action="store_true", help="do not fetch fees/revenue data")
    parser.add_argument("--timeout", type=float, default=120.0, help="HTTP timeout per request in seconds (default: 120)")
    args = parser.parse_args(argv)
    if args.min_tvl < 0 or not math.isfinite(args.min_tvl):
        parser.error("--min-tvl must be a finite number >= 0")
    if args.top < 0 or args.categories < 0:
        parser.error("--top and --categories must be >= 0")
    return args


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    started = time.monotonic()

    print(f"Fetching protocols from {PROTOCOLS_URL} ...")
    raw_protocols = fetch_json(PROTOCOLS_URL, timeout=args.timeout)
    if not isinstance(raw_protocols, list):
        raise SystemExit("error: unexpected /protocols payload (expected a list)")
    raw_protocols = [item for item in raw_protocols if isinstance(item, dict)]
    print(f"  {len(raw_protocols):,} protocols received")

    fees_lookup = revenue_lookup = None
    fees_url = revenue_url = None
    if not args.skip_fees:
        fees_url = FEES_URL_TEMPLATE.format(data_type="dailyFees")
        revenue_url = FEES_URL_TEMPLATE.format(data_type="dailyRevenue")
        print("Fetching fees (dailyFees) ...")
        fees_lookup = build_metric_lookup(fetch_json(fees_url, timeout=args.timeout))
        print(f"  {len(fees_lookup[0]):,} protocols with fees data")
        print("Fetching revenue (dailyRevenue) ...")
        revenue_lookup = build_metric_lookup(fetch_json(revenue_url, timeout=args.timeout))
        print(f"  {len(revenue_lookup[0]):,} protocols with revenue data")

    # Sort every protocol by TVL descending, then keep those above the threshold.
    def sort_key(item: dict[str, Any]) -> tuple[float, str, str]:
        return (
            -(as_float(item.get("tvl")) or 0.0),
            (clean_text(item.get("name")) or "").lower(),
            str(item.get("slug") or ""),
        )

    def is_selected(item: dict[str, Any]) -> bool:
        tvl = as_float(item.get("tvl"))
        return tvl is not None and tvl >= args.min_tvl

    raw_protocols.sort(key=sort_key)
    selected = [item for item in raw_protocols if is_selected(item)]
    records = [
        build_record(raw, rank, fees_lookup, revenue_lookup)
        for rank, raw in enumerate(selected, start=1)
    ]
    category_rows = build_categories(records)

    generated_at = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    included_tvls = [record["tvl_usd"] for record in records if record["tvl_usd"] is not None]
    total_tvl = sum(included_tvls)
    snapshot: dict[str, Any] = {
        "generated_at": generated_at,
        "source_url": PROTOCOLS_URL,
        "fees_url": fees_url,
        "revenue_url": revenue_url,
        "min_tvl_usd": args.min_tvl,
        "protocols_listed_by_source": len(raw_protocols),
        "protocols_included": len(records),
        "protocols_excluded": len(raw_protocols) - len(records),
        "protocols_with_zero_or_missing_tvl": sum(
            1 for item in raw_protocols if (as_float(item.get("tvl")) or 0.0) <= 0
        ),
        "total_tvl_usd": round(total_tvl, 2),
        "total_tvl_excluding_cex_usd": round(
            sum(record["tvl_usd"] or 0.0 for record in records if (record["category"] or "") != "CEX"), 2
        ),
        "median_tvl_usd": round(statistics.median(included_tvls), 2) if included_tvls else 0.0,
        "categories": len(category_rows),
        "chains": len({chain for record in records for chain in record["chains"]}),
        "protocols_with_market_cap": sum(1 for record in records if record["mcap_usd"] is not None),
        "protocols_with_fees_data": sum(1 for record in records if record["fees_24h_usd"] is not None),
        "protocols_with_revenue_data": sum(1 for record in records if record["revenue_24h_usd"] is not None),
        "top_protocol": records[0]["name"] if records else None,
        "top_protocol_slug": records[0]["slug"] if records else None,
    }

    output_dir: Path = args.output_dir
    output_dir.mkdir(parents=True, exist_ok=True)
    write_csv(output_dir / "protocols.csv", CSV_COLUMNS, [record_to_csv_row(r) for r in records])
    write_csv(output_dir / "categories.csv", CATEGORY_COLUMNS, [category_to_csv_row(r) for r in category_rows])
    with (output_dir / "protocols.json").open("w", encoding="utf-8") as handle:
        json.dump(records, handle, indent=2, ensure_ascii=False)
        handle.write("\n")
    with (output_dir / "snapshot.json").open("w", encoding="utf-8") as handle:
        json.dump(snapshot, handle, indent=2, ensure_ascii=False)
        handle.write("\n")

    print(f"Wrote {output_dir / 'protocols.csv'} ({len(records):,} rows, TVL >= ${args.min_tvl:,.0f})")
    print(f"Wrote {output_dir / 'protocols.json'}")
    print(f"Wrote {output_dir / 'categories.csv'} ({len(category_rows):,} categories)")
    print(f"Wrote {output_dir / 'snapshot.json'}")

    if not args.no_readme:
        sections = {
            "STATS": render_stats(snapshot),
            "TOP": render_top_table(records, args.top),
            "CATEGORIES": render_category_table(category_rows, args.categories),
        }
        if update_readme(args.readme, sections):
            print(f"Updated tables in {args.readme}")

    print(
        f"Done in {time.monotonic() - started:.1f}s — "
        f"{len(records):,} protocols, combined TVL {fmt_usd_short(total_tvl)}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
