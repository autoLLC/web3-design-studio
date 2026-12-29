"""Check a draft for internal consistency. No publication, address resolution or external requests."""
import argparse
import json
from pathlib import Path
import re
import sys
from datetime import datetime


DEMO_LABEL = re.compile(
    r"""(?:^|[\s(\[{"'“‘])demo(?:-only)?(?=$|[\s.,:;!?\])}"'”’])""", re.I
)


def exact_reply(network, mint, reply):
    """The entire reply must consist of a network field and an address field."""
    if not all(isinstance(v,str) and v.strip() for v in (network,mint,reply)):
        return False
    if network != network.strip() or any(not c.isprintable() for c in network):
        return False
    pattern = (r'(?:(?i:network):[ \t]*)?' + re.escape(network)
               + r'(?:\s+|\s*\|\s*)(?:(?i:mint|address):[ \t]*)?' + re.escape(mint))
    return re.fullmatch(pattern, reply.strip()) is not None


def inspect(d):
    status=d['status']
    if status not in ('demo','prelaunch','live','product'):
        raise ValueError('unsupported stage')
    issues=[]
    if any(d.get(k) is not True for k in ('rightsReviewed','proofReviewed','mediaMatchesState')):
        issues.append('review incomplete')
    def nonblank(value):
        return isinstance(value,str) and bool(value.strip())
    if not isinstance(d.get('claims'),list) or not d['claims'] or any(not nonblank(item.get('claim')) or not nonblank(item.get('evidence')) or item.get('verified') is not True for item in d['claims']):
        issues.append('claim evidence incomplete')
    main=d['main'].strip()
    alt=d['alt'].strip()
    if not main or not alt:
        issues.append('missing copy or media description')
    if status=='demo' and any(not DEMO_LABEL.search(field) for field in (main,alt)):
        issues.append('demo label missing')
    if status!='live':
        if d['mint'] is not None or d['reply'] is not None:
            issues.append('address reply must be withheld')
        if status in ('demo','prelaunch') and re.search(r'\b(live now|paid out|buy now|claim now|trading now)\b',main+' '+alt,re.I):
            issues.append('premature live wording')
    else:
        mint=d['mint']
        if not isinstance(mint,str) or not re.fullmatch(r'(0x[a-fA-F0-9]{40}|[1-9A-HJ-NP-Za-km-z]{32,44})',mint):
            issues.append('missing or unsupported address shape')
        if not exact_reply(d.get('network'),mint,d.get('reply')):
            issues.append('network and exact address required in separate reply')
        if d.get('independentMintCheck') is not True or not nonblank(d.get('source')):
            issues.append('mint review incomplete')
        try:
            checked=datetime.strptime(d['checkedAtUtc'],'%Y-%m-%dT%H:%M:%SZ')
            if checked.strftime('%Y-%m-%dT%H:%M:%SZ')!=d['checkedAtUtc']:
                raise ValueError()
        except (ValueError,KeyError,TypeError):
            issues.append('invalid UTC review time')
    address=r'(?<![a-zA-Z0-9])(0x[a-fA-F0-9]{40}|[1-9A-HJ-NP-Za-km-z]{32,44})(?![a-zA-Z0-9])'
    if re.search(address,main+' '+alt):
        issues.append('possible embedded address')
    if status=='live' and isinstance(d.get('reply'),str) and re.findall(address,d['reply'])!=[d['mint']]:
        issues.append('expected exactly one matching address in reply')
    if re.search(r'\b(guaranteed|risk.free|free money|guarantees?|guaranteeing)\b',main+' '+alt,re.I):
        issues.append('review unsupported promises')
    return issues


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('kit',type=Path)
    a=p.parse_args()
    try:
        issues=inspect(json.loads(a.kit.read_text(encoding='utf-8')))
        print(json.dumps({'issues':issues,'scope':'local consistency only'}))
        raise SystemExit(int(bool(issues)))
    except (TypeError,OSError,ValueError,KeyError,AttributeError):
        print('Invalid draft. See references/demo-kit.json.',file=sys.stderr)
        raise SystemExit(2)
