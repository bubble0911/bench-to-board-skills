"""Check a small, normalised, OFFLINE single-channel trace. One file = one run. No devices or transport libraries."""
import argparse,csv,json
from pathlib import Path
def check(rows,total,retries):
    if total<1 or retries<0:raise ValueError("invalid total/retries")
    start=False;terminal=None;run=None;current=None;seen={};done=set();count=0
    for n,r in enumerate(rows,2):
        count+=1; event=r["event"].strip(); rid=r["run"].strip()
        if not rid or (run is not None and rid!=run) or terminal:raise ValueError(f"line {n}: run mismatch/after terminal")
        run=rid
        if not start:
            if event!="BEGIN":raise ValueError("no BEGIN")
            start=True;continue
        if event in ("STOP","HARD_FAULT","END_FAIL"):terminal=event;current=None;continue
        if event=="END_OK":
            if current is not None or done!=set(range(1,total+1)):raise ValueError("premature complete")
            terminal=event;continue
        if event not in ("TRY","RETRYABLE","POINT_OK"):raise ValueError("unknown event "+event)
        p=int(r["point"]);a=int(r["attempt"])
        if not 1<=p<=total or p in done or not 1<=a<=1+retries:raise ValueError("invalid point or retry budget")
        if event=="TRY":
            if current is not None or a!=seen.get(p,0)+1:raise ValueError("attempt overlaps/out of order")
            current=(p,a);seen[p]=a
        elif current!=(p,a):raise ValueError("point not active")
        else:
            if event=="POINT_OK":done.add(p)
            current=None
    if terminal is None:raise ValueError("no terminal record")
    return dict(run=run,valid_points=len(done),expected=total,terminal=terminal,rows=count)
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("csv",type=Path);p.add_argument("--points",type=int,required=True);p.add_argument("--retries",type=int,default=0);v=p.parse_args()
    with v.csv.open(encoding="utf-8-sig",newline="") as f:print(json.dumps(check(csv.DictReader(f),v.points,v.retries)))
