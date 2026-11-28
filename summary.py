import csv, statistics, sys

def summarize(rows):
    """rows: list of dicts. Returns {column: stats} for numeric columns."""
    out = {}
    for col in rows[0].keys():
        vals = []
        for r in rows:
            try:
                vals.append(float(r[col]))
            except (ValueError, TypeError):
                vals = None
                break
        if vals:
            out[col] = {"n": len(vals), "min": min(vals), "max": max(vals),
                        "mean": statistics.fmean(vals), "median": statistics.median(vals)}
    return out

def main(path):
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    for col, s in summarize(rows).items():
        print(f"{col}: " + ", ".join(f"{k}={v:g}" for k, v in s.items()))

if __name__ == "__main__":
    main(sys.argv[1])
