"""A complete, local example for Chapter 15. One currency, full unit refunds."""
from pathlib import Path
import pandas as pd

BASE = Path(__file__).resolve().parent

def read_data(folder=BASE):
    return tuple(pd.read_csv(Path(folder) / name, dtype=str, keep_default_na=False)
                 for name in ("sales.csv", "returns.csv"))

def require(ok, reason):
    if not ok:
        raise ValueError(reason)

def prepare(df, names, amounts):
    require(set(df.columns) == set(names.split()), "unexpected schema")
    x = df.copy()
    for k in x:
        require(x[k].notna().all(), "missing value")
        x[k] = x[k].astype("string").str.strip()
        require(x[k].ne("").all(), "empty field")
    for k in amounts.split():
        require(x[k].str.fullmatch("[1-9][0-9]{0,5}").all(), "quantity or price")
        x[k] = x[k].astype("int64")
    x["date"] = pd.to_datetime(x.date, format="%Y-%m-%d", utc=True)
    return x

def summarize(sales, returns, stop="2026-03-01"):
    s = prepare(sales, "line order branch sku date qty cents", "qty cents")
    r = prepare(returns, "event line date units", "units").drop_duplicates()
    require(s.line.is_unique and r.event.is_unique, "duplicate key")
    require(r.line.isin(s.line).all(), "orphan return")
    require(r.date.ge(r.line.map(s.set_index("line").date)).all(), "early return")
    end = pd.Timestamp(stop, tz="UTC")
    require(end.is_month_start and end == end.normalize(), "use a month boundary")
    s = s.loc[s.date < end].copy()
    r = r.loc[r.date < end].copy()
    require(0 < len(s) <= 1000000 and len(r) <= 1000000, "batch size")
    s = s.sort_values("line").reset_index(drop=True)
    s["back"] = s.line.map(r.groupby("line").units.sum()).fillna(0).astype("int64")
    require(s.back.le(s.qty).all(), "excess return")
    s["gross"] = s.qty * s.cents
    s["net"] = s.gross - s.back * s.cents
    r["value"] = -r.units * r.line.map(s.set_index("line").cents)
    flow = pd.concat([s.set_index("date").gross, r.set_index("date").value])
    months = pd.date_range(s.date.min().normalize().replace(day=1), end,
                           freq="MS", inclusive="left")
    monthly = flow.resample("MS").sum().reindex(months, fill_value=0).astype("int64")
    require(monthly.sum() == s.net.sum(), "ledger does not balance")
    by = s.groupby("branch")[["qty", "back", "gross", "net"]].sum()
    by["rate"] = by.back / by.qty
    products = s.groupby("sku").net.sum().sort_values(ascending=False,kind="stable")
    s["date"] = s.date.dt.strftime("%Y-%m-%d")
    return {"Lines": s, "Branches": by.reset_index(),
            "Activity": pd.DataFrame({"month": months.strftime("%Y-%m"),
                                      "net": monthly.to_numpy()}),
            "Products": products.reset_index(),
            "Summary": pd.DataFrame({"stop_exclusive_utc":[stop],
                "gross":[s.gross.sum()], "refund":[-r.value.sum()],
                "net":[s.net.sum()], "unit_rate":[s.back.sum()/s.qty.sum()]})}

def export(tables, folder):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    with pd.ExcelWriter(folder/"report.xlsx", engine="openpyxl") as w:
        for name in ("Summary","Lines","Branches","Activity","Products"):
            tables[name].to_excel(w, sheet_name=name, index=False)
        pd.DataFrame(columns=["reason"]).to_excel(w, sheet_name="Exceptions", index=False)
    tables["Lines"].to_csv(folder/"lines.csv", index=False)
    d = tables["Branches"]
    fig, ax = plt.subplots(figsize=(5,3),layout="constrained")
    bars = ax.bar(d.branch, 100*d.rate, color="#08776F")
    ax.bar_label(bars, labels=[f"{x.rate:.1%} ({x.back}/{x.qty})" for x in d.itertuples()])
    ax.set(ylim=(0,max(10,120*d.rate.max())),ylabel="Units returned (%)",xlabel="Branch",
           title="Unit returns by branch • USD sales cohort")
    fig.savefig(folder/"rates.png",dpi=300)
    plt.close(fig)

if __name__ == "__main__":
    result = summarize(*read_data())
    export(result,Path("output"))
    print(result["Summary"].to_string(index=False))
