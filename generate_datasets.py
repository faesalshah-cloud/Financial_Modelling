"""Execute original models and collect their CSV exports centrally."""
from pathlib import Path
import subprocess
import sys
import shutil

ROOT = Path(__file__).resolve().parent
def generate():
    jobs = [('education', ROOT/'main.py', ROOT/'outputs')]
    for script in sorted(ROOT.glob('[0-9][0-9]_*/*_financial_model.py')):
        sector = script.parent.name.split('_', 1)[1]
        source = script.parent/'outputs'
        if sector != 'infrastructure':
            source = source/sector
        jobs.append((sector, script, source))
    if len(jobs) != 12:
        raise RuntimeError(f'Expected 12 models, found {len(jobs)}')
    for sector, script, source in jobs:
        subprocess.run([sys.executable, str(script)], cwd=script.parent, check=True)
        target = ROOT/'datasets'/sector
        target.mkdir(parents=True, exist_ok=True)
        for name in ('financial_statements.csv', 'sensitivity.csv', 'scenario_summary.csv' if sector == 'infrastructure' else 'valuations.csv'):
            shutil.copyfile(source/name, target/name)
    return [job[0] for job in jobs]

if __name__ == '__main__':
    generate()
