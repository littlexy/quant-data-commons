"""Download a single A-share symbol using Tushare's official SDK."""

import argparse
import csv
from datetime import date, datetime, timedelta
from decimal import Decimal
from getpass import getpass
import os
from pathlib import Path
import re
import sys
from tempfile import NamedTemporaryFile

FIELDS = (
    "symbol", "trade_date", "open", "high", "low", "close",
    "volume_shares", "amount_cny",
)


def fetch_daily(client, symbol, start, end):
    rows = []
    while start <= end:
        # Keep each query below a year of rows, including on trial accounts.
        batch_end = min(start + timedelta(days=299), end)
        frame = client.daily(
            ts_code=symbol,
            start_date=start.strftime("%Y%m%d"),
            end_date=batch_end.strftime("%Y%m%d"),
        )
        for record in frame.to_dict("records"):
            rows.append({
                "symbol": record["ts_code"],
                "trade_date": datetime.strptime(record["trade_date"], "%Y%m%d").date().isoformat(),
                "open": record["open"],
                "high": record["high"],
                "low": record["low"],
                "close": record["close"],
                "volume_shares": Decimal(str(record["vol"])) * 100,
                "amount_cny": Decimal(str(record["amount"])) * 1000,
            })
        start = batch_end + timedelta(days=1)
    return sorted(rows, key=lambda row: row["trade_date"])


def write_csv(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(
        mode="w", newline="", encoding="utf-8", dir=path.parent, delete=False
    ) as output:
        temporary = Path(output.name)
        try:
            writer = csv.DictWriter(output, fieldnames=FIELDS)
            writer.writeheader()
            writer.writerows(rows)
            output.close()
            temporary.replace(path)
        finally:
            temporary.unlink(missing_ok=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--code", required=True, help="e.g. 000001.SZ")
    parser.add_argument("--start", required=True, type=date.fromisoformat, metavar="YYYY-MM-DD")
    parser.add_argument("--end", required=True, type=date.fromisoformat, metavar="YYYY-MM-DD")
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    symbol = args.code.upper()
    if not re.fullmatch(r"[0-9]{6}\.(SH|SZ|BJ)", symbol):
        parser.error("--code must be six digits followed by .SH, .SZ, or .BJ")
    if args.start > args.end:
        parser.error("--start must be on or before --end")
    try:
        import tushare
    except ImportError:
        parser.exit(1, "Install the SDK with python -m pip install -r requirements.txt\n")
    token = os.getenv("TUSHARE_TOKEN")
    if not token and sys.stdin.isatty():
        token = getpass("Tushare token: ").strip()
    if not token:
        parser.exit(1, "Set TUSHARE_TOKEN before running this command.\n")
    try:
        rows = fetch_daily(tushare.pro_api(token), symbol, args.start, args.end)
    except Exception as error:
        message = str(error).replace(token, "[redacted]")
        parser.exit(1, f"Tushare download failed: {message}\n")
    if not rows:
        parser.exit(1, "No daily records returned for the requested symbol and dates.\n")
    try:
        write_csv(args.output, rows)
    except OSError as error:
        parser.exit(1, f"Could not save CSV: {error}\n")
    print(f"Saved {len(rows)} rows to {args.output}")


if __name__ == "__main__":
    main()
