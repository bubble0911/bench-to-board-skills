"""Teaching/procurement helper. Decimal, same SKU aggregated before rounding; no web access or orders."""
import argparse, csv, json
from decimal import Decimal
from pathlib import Path
def calculate(rows,boards=1):
    if boards < 1: raise ValueError("boards must be positive")
    items={}
    for r in rows:
        k=r["sku"].strip()
        if not k or int(r["demand"])<0: raise ValueError("missing SKU or negative demand")
        terms=tuple(r[s].strip() for s in ("moq","order_step","base","tiers","stock","currency"))
        if k in items and terms!=items[k][0]: raise ValueError("inconsistent quote for "+k)
        items[k]=(terms,items.get(k,(None,0))[1]+int(r["demand"])*boards)
    out=[];totals={};ready=True
    for k,((mo,st,base,tiers,stock,cur),d) in sorted(items.items()):
        m,s=int(mo),int(st)
        if min(m,s)<1 or base not in ("zero","moq") or not cur: raise ValueError("MOQ/step/base/currency")
        anchor=0 if base=="zero" else m
        buy=0 if d==0 else anchor+((max(d,m)-anchor+s-1)//s)*s
        # Chooses the price tier reached by the minimum feasible order; not a minimum-cost optimizer.
        bands=sorted((int(n),Decimal(p)) for n,p in (i.split(":") for i in tiers.split(";") if i))
        if any(n<1 or p<0 for n,p in bands) or len({n for n,_ in bands})!=len(bands):raise ValueError("invalid price tiers")
        available=[p for n,p in bands if n<=buy]; bill=Decimal(0) if buy==0 else buy*available[-1] if available else None
        if stock and int(stock)<0:raise ValueError("negative stock")
        ok=buy==0 or (stock!="" and int(stock)>=buy and bill is not None)
        ready &= ok
        if bill is not None:totals[cur]=totals.get(cur,Decimal(0))+bill
        out.append(dict(sku=k,need=d,buy=buy,extra=buy-d,amount=str(bill) if bill is not None else None,currency=cur,stock=int(stock) if stock else None,orderable=ok))
    if not out:raise ValueError("empty BOM")
    return dict(items=out,known_subtotals={c:str(v) for c,v in totals.items()},all_lines_covered=ready)
if __name__=="__main__":
    a=argparse.ArgumentParser(description=__doc__);a.add_argument("csv",type=Path);a.add_argument("--boards",type=int,default=1);v=a.parse_args()
    with v.csv.open(encoding="utf-8-sig",newline="") as f:print(json.dumps(calculate(csv.DictReader(f),v.boards),ensure_ascii=False,indent=2))
