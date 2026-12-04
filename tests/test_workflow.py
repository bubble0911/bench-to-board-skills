"""Offline, standard-library release checks. Uses only synthetic fixtures; no hardware/EDA access."""
import csv,io,importlib.util,json,math,re,subprocess,sys,tempfile,unittest
from pathlib import Path
from urllib.parse import unquote
R=Path(__file__).resolve().parents[1];S=R/"skills"
def mod(folder,file):
    p=S/folder/"scripts"/file;spec=importlib.util.spec_from_file_location(file.split('.')[0],p)
    v=importlib.util.module_from_spec(spec);spec.loader.exec_module(v);return v
class TestWorkflow(unittest.TestCase):
 def test_catalog_and_clinic(self):
    clinic=(R/"docs/CLINIC.md").read_text("utf8");readme=(R/"README.md").read_text("utf8");skills=sorted(S.glob('*/SKILL.md'))
    self.assertEqual(len(skills),20)
    for f in skills:
        name=f.parent.name;t=f.read_text('utf8')
        self.assertIn('name: '+name+'\n',t);self.assertIn('description:',t);self.assertIn(name+'/SKILL.md',clinic);self.assertIn(name+'/SKILL.md',readme)
        self.assertTrue(any((f.parent/'assets').iterdir()))
        if name!='bench-coengineer':self.assertIn('工位边我会追问',t)
    for f in R.rglob('*.md'):
        if '.git' in f.parts:continue
        for target in re.findall(r'\[[^\]\n]+\]\(([^)\n ]+)\)',f.read_text('utf8')):
            if target.startswith(('http:','https:','#','mailto:')):continue
            p=(f.parent/unquote(target.split('#')[0])).resolve()
            self.assertTrue(p.is_relative_to(R) and p.is_file(),(f,target))
 def test_procurement_group(self):
    d='bench-parts-procurement';q=mod(d,'quote.py')
    with (S/d/'assets/quote-input.csv').open(encoding='utf8') as f:rows=list(csv.DictReader(f))
    v=q.calculate(rows);self.assertEqual([x['buy'] for x in v['items']],[5,15]);self.assertEqual(v['known_subtotals'],{'CNY':'12.00'})
    v=q.calculate(rows,2);self.assertEqual([x['buy'] for x in v['items']],[9,30]);self.assertEqual(v['known_subtotals'],{'CNY':'18.60'})
    self.assertFalse(q.calculate([dict(rows[0],stock='')])['all_lines_covered'])
    self.assertFalse(q.calculate([dict(rows[0],tiers='')])['all_lines_covered'])
    with self.assertRaises(ValueError):q.calculate([rows[0],dict(rows[0],base='moq')])
 def test_physical_endpoints(self):
    d=mod('bench-schematic-design','netdiff.py')
    def xml(a,b,rev=False):return '<export><components><comp ref="U1"><value>AMP</value><footprint>PKG</footprint></comp></components><nets>'+''.join('<net name="%s"><node ref="U1" pin="%s"/></net>'%x for x in ([('IN',a),('REF',b)][::-1] if rev else [('IN',a),('REF',b)]))+'</nets></export>'
    with tempfile.TemporaryDirectory() as t:
        p=Path(t)/'a.xml';q=Path(t)/'b.xml';p.write_text(xml('1','2'),'utf8');q.write_text(xml('1','2',True),'utf8');self.assertFalse(any(d.diff(p,q).values()))
        q.write_text(xml('2','1'),'utf8');self.assertEqual(len(d.diff(p,q)['pin_nets']),2)
        q.write_text(xml('1','1'),'utf8')
        with self.assertRaises(ValueError):d.diff(p,q)
 def test_trace(self):
    n='bench-transport-workbench';m=mod(n,'runcheck.py')
    with (S/n/'assets/reconnect-sequence.csv').open(encoding='utf8') as f:r=list(csv.DictReader(f))
    self.assertEqual(m.check(r,2,1)['valid_points'],2)
    for wrong in (r[:-1],r[:5]+r[-1:],r+[r[-1]],r[:4]+[dict(r[4],run='other')]+r[5:]):
        with self.assertRaises(ValueError):m.check(wrong,2,1)
    with self.assertRaises(ValueError):m.check(r,2,0)
    h=r[:2]+[dict(r[1],event='HARD_FAULT')]
    self.assertEqual(m.check(h,2,1)['terminal'],'HARD_FAULT')
    with self.assertRaises(ValueError):m.check(h+r[2:],2,1)
 def test_complex(self):
    raw,g,z=mod('bench-calibration-data','complex_demo.py').demo()
    self.assertAlmostEqual(z.real,g.real*raw.real-g.imag*raw.imag);self.assertLess(abs(z),abs(raw));self.assertGreater(z.real,raw.real)
 def test_install_previews_and_refuses_overwrite(self):
    with tempfile.TemporaryDirectory() as tmp:
        dst=Path(tmp)/'test';args=[sys.executable,'-B',str(R/'tools/install.py'),'--target',str(dst),'bench-pcb-routing']
        self.assertEqual(subprocess.run(args,capture_output=True).returncode,0);self.assertFalse(dst.exists())
        self.assertEqual(subprocess.run(args+['--apply'],capture_output=True).returncode,0);self.assertTrue((dst/'bench-pcb-routing/SKILL.md').is_file())
        self.assertNotEqual(subprocess.run(args+['--apply'],capture_output=True).returncode,0)
if __name__=="__main__":unittest.main(verbosity=2)
