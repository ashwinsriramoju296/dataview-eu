"""KPI delta helpers for EU data-app dashboards."""


def with_delta(rows, value_key="value"):
    out = []
    prev = None
    for row in rows:
        item = dict(row)
        cur = item[value_key]
        if prev in (None, 0):
            item["delta"] = None
            item["pct"] = None
        else:
            item["delta"] = cur - prev
            item["pct"] = round((cur - prev) / prev * 100, 2)
        out.append(item)
        prev = cur
    return out


def period_total(rows, value_key="value"):
    return sum(r[value_key] for r in rows)


def format_kpi(value, unit="EUR"):
    if value is None:
        return "n/a"
    return f"{value:,.2f} {unit}"
