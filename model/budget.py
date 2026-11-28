"""Planning arithmetic only; unknown supplier prices never become zero."""
from pathlib import Path
import json
from decimal import Decimal
import math

CATALOG = Path(__file__).resolve().parents[1] / "procurement" / "candidates.json"


def _money(value):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError("numeric monetary value required")
    if not math.isfinite(value) or value < 0:
        raise ValueError("finite nonnegative monetary value required")
    return Decimal(str(value))


def summarize(data):
    if data["currency"] != "USD" or data["status"] != "research_only":
        raise ValueError("unexpected currency or status")
    low = high = Decimal(0)
    seen = set()
    for item in data["planning_allowances"]:
        key = item["id"]
        if key in seen:
            raise ValueError("duplicate allowance")
        seen.add(key)
        a, b = _money(item["low"]), _money(item["high"])
        if a > b:
            raise ValueError("reversed allowance")
        low += a
        high += b
    listed = {}
    unknown = []
    for item in data["candidates"]:
        key = item["id"]
        if key in listed or key in unknown:
            raise ValueError("duplicate candidate")
        if item["decision"] not in ("unselected", "reference_only"):
            raise ValueError("research catalog cannot approve components")
        if item["price_usd"] is None:
            unknown.append(key)
        else:
            listed[key] = _money(item["price_usd"])
    return {"allowance_low": low, "allowance_high": high,
            "published_prices": listed, "unknown_prices": unknown}


if __name__ == "__main__":
    result = summarize(json.loads(CATALOG.read_text()))
    print(f"Mechanical planning allowance: USD {result['allowance_low']}–{result['allowance_high']} (not quotes)")
    print("Published prices, separate from allowance:", result["published_prices"])
    print("Unknown prices:", ", ".join(result["unknown_prices"]))
