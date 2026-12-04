"""Copy selected standalone skill folders. Preview by default. Existing folders are never merged or replaced."""
from pathlib import Path
import argparse,shutil
ROOT=Path(__file__).resolve().parents[1]/"skills"
def main():
    q=argparse.ArgumentParser(description=__doc__);q.add_argument("names",nargs="*");q.add_argument("--target",type=Path);q.add_argument("--apply",action="store_true");args=q.parse_args()
    choices={x.name:x for x in ROOT.iterdir() if (x/"SKILL.md").is_file()}
    if not args.names:print("\n".join(sorted(choices)));return
    if not args.target:q.error("--target directory required")
    if len(set(args.names))!=len(args.names) or any(n not in choices for n in args.names):q.error("invalid or duplicate skill")
    dst=args.target.expanduser().resolve()
    if dst==ROOT or ROOT in dst.parents:q.error("destination cannot be under source skills")
    for n in args.names:
        if (dst/n).exists():q.error("destination exists: "+str(dst/n))
    for n in args.names:print(("COPY " if args.apply else "PREVIEW ")+n+" -> "+str(dst/n))
    if args.apply:
        dst.mkdir(parents=True,exist_ok=True)
        for n in args.names:shutil.copytree(choices[n],dst/n,ignore=shutil.ignore_patterns("__pycache__","*.pyc"))
if __name__=="__main__":main()
