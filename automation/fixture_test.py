from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess, sys, json
root=Path(__file__).resolve().parents[1]
fixture=root/'benchmarks/fixture/reference.html'
with TemporaryDirectory() as t:
 p=Path(t)
 def run(name, html=fixture, ref=None, width=390):
  cmd=[sys.executable,str(root/'automation/visual_check.py'),'--html',str(html),'--out',str(p/name),'--width',str(width)]
  if ref: cmd+=['--reference',str(ref)]
  return subprocess.run(cmd,capture_output=True,text=True)
 a=run('a'); assert a.returncode==0,a.stderr
 ref=p/'a/actual.png'
 b=run('b',ref=ref); assert b.returncode==0,b.stderr
 assert json.loads((p/'b/result.json').read_text())['exact_changed_pixel_percent']==0
 print('PASS identical screenshot')
 changed=p/'changed.html'; changed.write_text(fixture.read_text().replace('#633e45','#123456'))
 c=run('c',changed,ref); assert c.returncode==0,c.stderr
 score=json.loads((p/'c/result.json').read_text())['exact_changed_pixel_percent']; assert 0<score<10
 assert (p/'c/diff.png').exists() and (p/'c/overlay.png').exists()
 print(f'PASS localized color change: {score:.4f}% pixels; diff and overlay exist')
 d=run('d',ref=ref,width=768); assert d.returncode!=0 and 'dimensions differ' in d.stderr
 print('PASS mismatched dimensions rejected')
 e=run('e',width=768); assert e.returncode==0,e.stderr
 print('PASS tablet viewport capture')
