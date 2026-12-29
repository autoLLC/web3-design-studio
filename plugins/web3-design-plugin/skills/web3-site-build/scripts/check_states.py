"""Replay a synthetic read trace and compare each visible state against a small independent model."""
import json
from pathlib import Path
import re
import argparse
import sys


def valid(v):
    return isinstance(v,str) and bool(re.fullmatch('[a-zA-Z][a-zA-Z0-9_-]{0,47}',v))


def check(data):
    if data['label']!='DEMO ONLY' or not isinstance(data['events'],list) or not data['events']:
        raise ValueError('expected nonempty synthetic trace')
    selected=pending=value=state=None
    requests={}
    issues=[]
    for i,event in enumerate(data['events'],1):
        kind=event['action']
        request=event['request']
        if not valid(request) or not valid(event['source']):
            raise ValueError('use synthetic IDs')
        if kind=='load':
            if request in requests:
                issues.append([i,'request reused'])
                continue
            pending=request
            if selected!=event['source']:
                value=None
            selected=event['source']
            requests[request]=selected
            state='pending' if value is None else 'refreshing'
        elif kind in ('receive','error'):
            if request not in requests:
                issues.append([i,'unknown response'])
                continue
            if request==pending:
                pending=None
                payload=event.get('payload') or {}
                raw=payload.get('raw')
                usable=(kind=='receive' and payload.get('source')==selected and
                        isinstance(raw,str) and bool(re.fullmatch('0|[1-9][0-9]*',raw)))
                if usable:
                    value=raw
                    state='ready'
                else:
                    state='unavailable' if value is None else 'stale'
        else:
            raise ValueError('unknown event')
        for field,expected in [('state',state),('displayRaw',value),('source',selected)]:
            if event[field]!=expected:
                issues.append([i,field+' mismatch'])
    return {'events':len(data['events']),'mismatches':issues}


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('trace',type=Path)
    args=parser.parse_args()
    try:
        result=check(json.loads(args.trace.read_text(encoding='utf-8')))
        print(json.dumps(result))
        raise SystemExit(int(bool(result['mismatches'])))
    except (KeyError,ValueError,OSError,TypeError,AttributeError):
        print('Expected a valid synthetic JSON trace. See references/demo-trace.json.',file=sys.stderr)
        raise SystemExit(2)
