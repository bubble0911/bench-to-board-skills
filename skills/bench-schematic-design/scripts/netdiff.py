"""Compare KiCad XML endpoints/net names and selected component procurement fields. Read only. Not ERC or pin-function verification."""
import argparse,collections,json
from pathlib import Path
import xml.etree.ElementTree as ET
def extract(path):
    root=ET.parse(path).getroot(); nets={}; parts={}
    for c in root.findall("./components/comp"):
        ref=c.get("ref")
        if not ref or ref in parts:raise ValueError("invalid/duplicate ref")
        ifields=sorted((f.get("name",""),f.text or "") for f in c.findall("./fields/field") if f.get("name","").lower() not in ("sheetname","sheetfile"))
        parts[ref]=(c.findtext("value",""),c.findtext("footprint",""),ifields)
    for net in root.findall("./nets/net"):
        name=net.get("name","")
        for p in net.findall("node"):
            ref,pin=p.get("ref"),p.get("pin")
            if ref not in parts or not pin:raise ValueError("invalid endpoint")
            key=ref+":"+pin
            if key in nets:raise ValueError("duplicate endpoint "+key)
            nets[key]=name
    if not parts or not nets:raise ValueError("empty/missing KiCad components or nets")
    return parts,nets
def diff(before,after):
    a,x=extract(before);b,y=extract(after)
    return {t:[{"key":k,"before":l.get(k),"after":r.get(k)} for k in sorted(l.keys()|r.keys()) if l.get(k)!=r.get(k)] for t,l,r in (("parts",a,b),("pin_nets",x,y))}
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("before",type=Path);p.add_argument("after",type=Path);v=p.parse_args()
    r=diff(v.before,v.after);print(json.dumps(r,ensure_ascii=False,indent=2));raise SystemExit(int(any(r.values())))
