"""Opt-in test runner for the trusted, complete distribution. No downloads or live integrations."""
import argparse, json, shutil, subprocess, sys
from pathlib import Path
BASE=Path(__file__).resolve().parents[2]
SUITE=[
 ('routes','web3-design-director','test_studio.py'),
 ('mark','brand-art-direction','test_mark.py'),
 ('components','panelui-web','pick.py','--check'),
 ('diagram','diagram-design','self_check.py','--offline','assets/example-process.html'),
 ('series','panelui-web','series.test.mjs'),
 ('wallet','web3-product-ux','wallet.test.mjs'),
 ('transfer','onchain-proof','test_transfer.py'),
 ('duplicates','onchain-proof','test_receipts.py'),
 ('round','onchain-proof','test_round.py'),
 ('cohort','web3-research','test_cohorts.py'),
 ('restart','web3-site-build','test_intents.py'),
 ('stale','web3-site-build','check_states.py','references/demo-trace.json'),
 ('lifecycle','solana-engineering','test_lifecycle.py'),
 ('edit','product-film','plan_edit.py','references/inspection-plan.json'),
 ('keyboard','design-finish-gate','test_keyboard.cjs','--chrome')
]
def run(row,chrome):
    name,folder,script,*args=row
    if name=='keyboard' and not chrome:return 'skipped','Needs --chrome, Node, Playwright and Chrome'
    cwd=BASE/folder
    file=cwd/'scripts'/script
    if not file.is_file() or not file.resolve().is_relative_to(BASE):return 'failed','Missing or invalid bundled script'
    if script.endswith('.py'):
        cmd=[sys.executable,'-B']
    else:
        node=shutil.which('node')
        if not node:return 'skipped','Node unavailable'
        cmd=[node]+(['--test'] if script.endswith('test.mjs') else [])
    try:
        p=subprocess.run(cmd+[str(file)]+args,cwd=cwd,timeout=50,capture_output=True,text=True,encoding='utf8',errors='replace')
    except subprocess.TimeoutExpired:return 'failed','Timeout'
    except OSError as e:return 'failed',type(e).__name__
    if p.returncode:
        return 'failed',(p.stderr or p.stdout)[-650:].replace(str(BASE),'[package]')
    return 'passed',''
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--chrome',action='store_true',help='Include the synthetic browser exercise in installed Chrome')
    p.add_argument('--only',action='append',choices=[x[0] for x in SUITE],help='Run a named check. Repeat as needed.')
    p.add_argument('--list',action='store_true')
    a=p.parse_args()
    if a.list:
        print(json.dumps({k:folder+'/scripts/'+name for k,folder,name,*_ in SUITE},indent=2));return 0
    results={}
    for row in SUITE:
        if a.only and row[0] not in a.only:continue
        state,info=run(row,a.chrome)
        results[row[0]]={'result':state,'note':info}
    print(json.dumps(results,indent=2))
    if any(r['result']=='failed' for r in results.values()):return 1
    if any(r['result']=='skipped' and (k!='keyboard' or a.chrome or a.only) for k,r in results.items()):return 2
    return 0
if __name__=='__main__':sys.exit(main())
