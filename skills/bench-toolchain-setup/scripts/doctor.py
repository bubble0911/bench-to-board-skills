"""Read-only local toolchain inventory. No network, subprocesses, package installs, device enumeration or project writes."""
import sys, json, argparse, shutil, re, os
from pathlib import Path
from importlib import metadata,util
ROOT=Path(__file__).resolve().parents[1]
BANNER='【开工前工具链提示】'
def inventory(dirs):
    found={}
    for dr in dirs:
        if not dr.is_dir():continue
        # Accept real declared names; a repository folder name may be different.
        for f in dr.glob('*/SKILL.md'):
            try:
                with f.open(encoding='utf-8-sig') as stream:s=stream.read(6000)
                fm=re.match(r'^---[^\S\n]*\r?\n(.*?)\r?\n---',s,re.S)
                name=re.search(r'(?m)^name:\s*([^\n]+)',fm.group(1))if fm else None
                if name:found.setdefault(name.group(1).strip().strip('"\''),str(f))
            except (OSError,UnicodeError):continue
    return found
def homes():
    p=Path.cwd(); h=Path.home()
    return [p/'.agents/skills',p/'.claude/skills',h/'.agents/skills', Path(os.environ.get('CODEX_HOME') or h/'.codex')/'skills',h/'.claude/skills']
def test_entry(t,bins,sdks):
    pr=t['probe']
    if pr=='manual':return '需人工确认','无可靠的无接触自动探测'
    if pr=='python':return ('已发现' if sys.version_info>=(3,9) else '当前版本不足'),str(sys.executable)+' '+sys.version.split()[0]
    kind,vs=pr.split(':',1)
    if kind=='skill':
        if vs in sdks:return '已发现',sdks[vs]
        return '未检出','所检查的项目／用户目录未见同声明名 Skill；插件还可能由宿主提供'
    if kind=='pkg':
        try:return '已发现',vs+' '+metadata.version(vs)+'（当前 Python 环境）'
        except metadata.PackageNotFoundError:return '未检出','当前解释器中没有对应发行包；其他 venv 请在目标解释器内重跑'
    if kind=='stdlib':return ('已发现',vs) if util.find_spec(vs.split('.')[0]) else ('未检出',vs)
    for n in vs.split('|'):
        p=shutil.which(n,path=os.pathsep.join(str(x) for x in bins))
        if p:return '已发现',p
    if os.name=='nt':
        for root in filter(None,[os.environ.get('ProgramFiles'),os.environ.get('ProgramFiles(x86)')]):
            for pat in t.get('aliases',[]):
                try:
                    f=next((p for p in Path(root).glob(pat) if p.is_file()),None)
                except OSError:f=None
                if f:return '已发现',str(f)
    return '未检出','PATH 与指定 bin 目录未找到；便携安装可用 --bin-dir'
def main(argv=None):
    if not sys.stdout.isatty() and hasattr(sys.stdout,'reconfigure'):sys.stdout.reconfigure(encoding='utf-8')
    registry=json.loads((ROOT/'assets/toolchain.json').read_text('utf8'));profiles=registry['profiles']
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--profile',action='append',choices=list(profiles)+['all'],help='可重复；缺省 start');p.add_argument('--bin-dir',type=Path,action='append',default=[]);p.add_argument('--skill-dir',type=Path,action='append',default=[],help='补充包含多个技能目录的父目录');p.add_argument('--json',action='store_true');p.add_argument('--list',action='store_true');p.add_argument('--choose',action='store_true',help='供人双击启动器选择一次路线');args=p.parse_args(argv)
    if args.choose:
        if args.json:p.error('--choose is interactive; use --profile with --json')
        print(BANNER,'输入你要做的环节（如 kicad sim），不会安装软件：')
        for k,v in profiles.items():print('  '+k+' — '+v)
        try:pick=input('环节：').strip().split()
        except EOFError:pick=[]
        if not pick or not all(t in profiles for t in pick):print('没有选择有效环节。请阅读 docs/TOOLCHAIN.md。');return
        args.profile=pick
    selected=list(dict.fromkeys(args.profile or ['start']));allp=list(profiles) if 'all'in selected else selected
    if args.list:
        if args.json:print(json.dumps({'notice':BANNER,'profiles':profiles},ensure_ascii=False))
        else:
            print(BANNER,'先选要做的事，不必整套安装。')
            for k,v in profiles.items():print(k,'—',v)
        return
    dirs=[x.expanduser()for x in args.skill_dir]+homes();sdks=inventory(dirs)
    bins=[x.expanduser()for x in args.bin_dir]+[Path(x)for x in os.get_exec_path() if x]
    rows=[]
    for t in registry['items']:
        if set(t['profiles']).isdisjoint(allp):continue
        state,where=test_entry(t,bins,sdks)
        rows.append(dict(id=t['id'],name=t['name'],role='可选' if t['optional'] else '该工作路线的基础项',state=state,evidence=where,source=t['url'],install_hint=t['install'],verify=t['check']))
    message=BANNER+' 这次做：'+'、'.join(profiles[k]for k in allp)+'。我会告诉你已发现、缺少或待确认的工具以及安装入口。只读检查，不安装、不配对、不烧录。'
    if args.json:print(json.dumps(dict(notice=message,profiles=allp,items=rows),ensure_ascii=False,indent=2));return
    print(message)
    for pred,heading in [(lambda r:r['role']!='可选' and r['state']=='已发现','已发现'),(lambda r:r['role']!='可选' and r['state']!='已发现','需要补装或人工确认'),(lambda r:r['role']=='可选','可选配套（按所做环节决定）')]:
        rr=[r for r in rows if pred(r)]
        print('\n'+heading+'：')
        if not rr:print('  无。')
        for r in rr:
            print('  '+r['name']+' — '+r['state']+'；'+r['evidence'])
            if r['state']!='已发现':print('    '+r['install_hint']+(' '+r['source'] if r['source'] else ''))
    print('\n软件出现不等于工程已验证。下一步验什么：')
    for r in rows:
        if r['role']!='可选':print('  '+r['name']+'：'+r['verify'])
if __name__=='__main__':main()
