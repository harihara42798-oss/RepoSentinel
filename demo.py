"""Build a temporary, harmless demo repository and generate local reports."""
from pathlib import Path
import subprocess
import tempfile
from reposentinel.cli import main

with tempfile.TemporaryDirectory() as tmp:
    def git(*args):
        subprocess.run(['git','-C',tmp,*args], check=True, capture_output=True)
    git('init'); git('config','user.name','RepoSentinel Demo'); git('config','user.email','demo@example.invalid')
    file = Path(tmp)/'.github/workflows/demo.yml'; file.parent.mkdir(parents=True)
    file.write_text('name: Demo\npermissions: read-all\n',encoding='utf-8')
    git('add','.'); git('commit','-m','Baseline')
    file.write_text('name: Demo\npermissions: write-all\n',encoding='utf-8')
    git('add','.'); git('commit','-m','Introduce excessive permissions')
    file.write_text('name: Demo\npermissions: read-all\n', encoding='utf-8')
    git('add','.'); git('commit','-m','Restore read permissions')
    raise SystemExit(main(['--repo',tmp,'--history','3','--html','report.html','--json','report.json']))
