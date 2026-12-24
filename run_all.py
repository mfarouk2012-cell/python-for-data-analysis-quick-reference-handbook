import json,subprocess,sys,tempfile
from pathlib import Path
root=Path(__file__).resolve().parent
expected=json.loads((root/'expected.json').read_text())
fail=[]
for path,out in expected.items():
 with tempfile.TemporaryDirectory() as wd:
  r=subprocess.run([sys.executable,'-B',str(root/path)],cwd=wd,text=True,capture_output=True,timeout=60)
  if r.returncode or r.stdout.strip()!=out or r.stderr:
   print(path,r.stdout,r.stderr[:450],out);fail.append(path)
print(len(expected)-len(fail),'of',len(expected),'outputs matched')
if fail:sys.exit(1)
