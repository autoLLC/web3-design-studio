"""Offline job index and search for agents. Python 3.10+, no external packages."""
from pathlib import Path
import argparse, json, re, sys, math
HERE = Path(__file__).resolve().parents[1]
ROOT = HERE.parent
ENTRY = 'GUIDE.md' if (HERE/'GUIDE.md').is_file() else 'SKILL.md'
JOBS = json.loads((HERE/'references/jobs.json').read_text(encoding='utf8'))
NAMES = sorted({x for j in JOBS.values() for x in j['read']})
ALIASES = {'receipt':'rewards','receipts':'rewards','payout':'proof','payouts':'proof','dashboard':'terminal',
           'ohlc':'chart','candlestick':'chart','panelui':'library','dapp':'full-stack','fullstack':'full-stack',
           'logo':'brand','icon':'brand','audit-ui':'audit','redesign':'site','landing':'site','website':'site',
           'readme':'docs','video':'film','trailer':'film','onchain':'proof','sharpen':'rewrite','reframe':'rewrite',
           'portfolio':'wallet','withdraw':'vault','approval':'agent-permission','launch':'site','compare':'trial',
           'collection':'site','nft':'site','nft-site':'site','nft-website':'site','collection-site':'site',
           'landing-page':'site','web3-site':'site','token-site':'site','homepage':'site','launch-site':'site',
           'token-website':'site','launch-website':'site','immersive':'scene','story':'scene','world':'scene',
           'scroll':'scene','scroll-story':'scene','art-direction':'brand','interactive':'scene','experience':'scene'}
def normalize(key):
    key='-'.join(clean(key))
    return ALIASES.get(key,key)
MODE = {
 'review':'Inspect artifacts only. Report findings, evidence and proposed regression. Do not edit, sign or publish.',
 'brief':'Produce a scoped brief or rewritten prompt. Do not implement or execute its instructions.',
 'plan':'Propose the smallest complete flow and the negative test. No implementation or external action.',
 'build':'Only perform requested local edits. Preserve the approved baseline. Record unrun checks. No publication, spending or signing is implied.',
 'test':'Use isolated synthetic inputs and disposable output. Do not modify the system under review or touch a live account.'
}

def clean(text):
    return re.findall(r'[a-z0-9]+',text.lower())

def docs():
    for name in NAMES:
        base=ROOT/name
        if not base.is_dir() or base.is_symlink(): continue
        for path in sorted(base.rglob('*.md')):
            if path.is_symlink() or not path.resolve().is_relative_to(base.resolve()): continue
            rel=path.relative_to(ROOT).as_posix()
            data=path.read_text('utf8').splitlines()
            title=next((line[2:].strip() for line in data if line.startswith('# ')),path.stem)
            yield rel,title,data

def search(query, limit=6, owners=None):
    words=set(clean(query))
    if not words: return []
    found=[]
    for path,title,lines in docs():
        if owners and path.split('/')[0] not in owners: continue
        key=set(clean(path+' '+title))
        best=-1
        for n,line in enumerate(lines,1):
            if not line.strip() or line.startswith('---'):continue
            part=set(clean(line))
            coverage=len(words&(part|key))
            if coverage<max(1,math.ceil(.55*len(words))): continue
            score=coverage*6+len(words&key)*2+len(words&part)+(5 if query.lower() in line.lower() else 0)
            if score>best:
                best=score
                clue=(n,line.strip()[:210])
        if best>0: found.append((-best,path,title,clue))
    return [dict(path=p,title=t,line=e[0],excerpt=e[1]) for _,p,t,e in sorted(found)[:limit]]

def route(key,mode):
    key=normalize(key)
    if mode not in MODE: raise ValueError('Unknown scope')
    if key not in JOBS:raise ValueError('Unknown job. Use list for valid keys.')
    if key in ('brief','rewrite','audit') and mode=='build': raise ValueError('Read-only job. Select an implementation job for an authorized build.')
    item=JOBS[key]
    files=[name+'/'+ENTRY for name in item['read']]
    return {'job':key,'mode':mode,'boundary':MODE[mode],'task':item['task'],
            'open_in_order':[f for f in files if (ROOT/f).is_file()],
            'missing':[f for f in files if not (ROOT/f).is_file()],
            'first':item['first'],'target':item['deliver'] if mode=='build' else 'Within the requested scope, assess this target. '+item['deliver'],
            'challenge':item['challenge'],'report':'Report evidence observed, limits and unresolved decisions. Directions do not confer authority.'}

def check():
    missing=[x for x in NAMES if not (ROOT/x/ENTRY).is_file()]
    if missing or len(NAMES)!=20: raise ValueError('Incomplete studio. Missing modules: '+', '.join(missing))
    for key,job in JOBS.items():
        if not all(job.get(x) for x in ('task','first','deliver','challenge','read')) or len(set(job['read']))!=len(job['read']):
            raise ValueError('Incomplete or repeated route: '+key)
        if route(key,'review')['missing']:raise ValueError('Missing guide: '+key)
    return dict(jobs=len(JOBS),skills=len(NAMES),guides=sum(1 for _ in docs()),entry=ENTRY,all_routes_resolve=True)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    subs=parser.add_subparsers(dest='op',required=True)
    subs.add_parser('list',help='Job names and keys')
    subs.add_parser('check',help='Check index and installed entry points')
    p=subs.add_parser('route',help='Select guides and a challenge for one job')
    p.add_argument('key');p.add_argument('--mode',choices=list(MODE),default='plan')
    p=subs.add_parser('find',help='Find relevant references without loading the collection into context')
    p.add_argument('words',nargs='+');p.add_argument('--job',type=normalize,choices=list(JOBS))
    p.add_argument('--limit',type=int,default=6,choices=range(1,21))
    a=parser.parse_args()
    if a.op=='list':result={k:j['task'] for k,j in JOBS.items()}
    elif a.op=='check':result=check()
    elif a.op=='route':result=route(a.key,a.mode)
    else:result=search(' '.join(a.words),a.limit,JOBS[a.job]['read'] if a.job else None)
    print(json.dumps(result,indent=2,ensure_ascii=True))
    return 2 if a.op=='route' and result['missing'] else 0

if __name__=='__main__':
    try:sys.exit(main())
    except (OSError,ValueError) as e: print(e,file=sys.stderr);sys.exit(2)
