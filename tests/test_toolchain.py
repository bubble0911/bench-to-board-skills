"""Portable synthetic onboarding tests: no network or instruments, no installs outside temp."""
import json,os,re,shutil,subprocess,sys,tempfile,unittest
from pathlib import Path
from unittest import mock
import importlib.util
R=Path(__file__).resolve().parents[1]; P=R/'skills/bench-toolchain-setup'; sc=P/'scripts/doctor.py';B='【开工前工具链提示】'
def read(p):return p.read_text('utf8')
def load(p):return json.loads(read(p))
def go(*args,env=None,stdin=None):
    rr=subprocess.run([sys.executable,'-B','-X','utf8',str(sc),*args],input=stdin,encoding='utf8',stdout=subprocess.PIPE,stderr=subprocess.PIPE,env=env,timeout=30)
    if rr.returncode:raise AssertionError(rr.stderr)
    return rr.stdout
class Onboarding(unittest.TestCase):
    def test_visible_on_all_entries(self):
        for f in [R/'README.md',R/'AGENTS.md',R/'GEMINI.md',R/'CLAUDE.md',R/'docs/START_HERE.md',R/'START_HERE.cmd',R/'.github/copilot-instructions.md',*(R/'skills').glob('*/SKILL.md')]:
            self.assertIn(B,'\n'.join(read(f).splitlines()[:17]),f)
        o=subprocess.check_output([sys.executable,'-X','utf8',str(R/'tools/install.py')],encoding='utf8');self.assertTrue(o.startswith(B))
    def test_manifest_and_source(self):
        v=load(P/'assets/toolchain.json');rows=v['items'];ids={i['id']for i in rows};self.assertEqual(len(ids),len(rows))
        for x in rows:
            self.assertTrue(set(x['profiles']).issubset(v['profiles']) and x['install'] and x['check'] and x['history'] and x['probe'])
            if x['url']:self.assertTrue(x['url'].startswith('https://'))
        lib=load(P/'assets/skill-sources.json')
        for x in lib:
            self.assertIn('skill-'+x['name'].lower(),ids)
            if x['upstream']:
                self.assertRegex(x['commit'],r'^[0-9a-f]{40}$');self.assertIn(x['commit']+'/'+x['path'],x['url']);self.assertTrue(x['path'].endswith('SKILL.md'))
        pairs={x['name']:x for x in lib}
        self.assertEqual(pairs['easyeda-schematic-net-fanout']['upstream'],'easyeda/easyeda-enhanced-schematic-skill')
        self.assertEqual(pairs['easyeda-agent']['path'],'.agents/skills/easyeda-agent/SKILL.md')
        self.assertIn('历史',pairs['easyeda-api']['evidence'])
        self.assertIn('可选',pairs['pcb-layout-review']['evidence'])
    def test_empty_path_and_manual(self):
        with tempfile.TemporaryDirectory()as tmp:
            env=os.environ.copy();env.update(PATH=tmp,ProgramFiles=tmp,CODEX_HOME=tmp,HOME=tmp,USERPROFILE=tmp);env['ProgramFiles(x86)']=tmp
            x=json.loads(go('--profile','easyeda','--json',env=env))
            self.assertIn(B,x['notice']);r={i['id']:i for i in x['items']}
            self.assertEqual(r['agent-cli']['state'],'未检出');self.assertEqual(r['agent-ext']['state'],'需人工确认');self.assertIn('quick-start',r['agent-ext']['source']);self.assertNotIn('idf',r)
            self.assertIn('需要补装或人工确认',go('--profile','sim',env=env));self.assertFalse(any(Path(tmp).iterdir()))
    def test_custom_tool_and_aliased_skill_folder(self):
        with tempfile.TemporaryDirectory()as tmp:
            p=Path(tmp);f=p/('easyeda.exe'if os.name=='nt' else 'easyeda');f.write_text('not a program','ascii');f.chmod(0o755)
            s=p/'skills'/'upstream-folder';s.mkdir(parents=True);(s/'SKILL.md').write_text('---\nname: easyeda-agent\ndescription: synthetic\n---\n','utf8')
            r={x['id']:x for x in json.loads(go('--profile','easyeda','--bin-dir',tmp,'--skill-dir',str(s.parent),'--json'))['items']}
            self.assertEqual(r['agent-cli']['state'],'已发现');self.assertIn(str(p),r['agent-cli']['evidence']);self.assertIn('upstream-folder',r['skill-easyeda-agent']['evidence'])
    def test_copy_standalone_without_repo(self):
        with tempfile.TemporaryDirectory()as tmp:
            p=Path(tmp)/'standalone';shutil.copytree(P,p)
            r=subprocess.run([sys.executable,'-B','-X','utf8',str(p/'scripts/doctor.py'),'--list','--json'],capture_output=True,encoding='utf8',cwd=tmp)
            self.assertEqual(r.returncode,0);o=json.loads(r.stdout);self.assertIn('easyeda-file',o['profiles']);self.assertNotIn('site-packages',o['profiles']);self.assertIn(B,o['notice'])
    def test_routes_and_interactive(self):
        x=go('--profile','firmware','--profile','bench');self.assertIn('ESP-IDF',x);self.assertIn('pySerial',x);self.assertNotIn('EDA Agent Connector',x)
        self.assertIn('嘉立创',go('--choose',stdin='easyeda\n'));self.assertIn('没有选择',go('--choose',stdin='not-a-profile\n'))
if __name__=='__main__':unittest.main(verbosity=2)
