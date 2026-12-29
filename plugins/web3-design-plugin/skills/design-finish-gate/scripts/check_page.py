"""Capture isolated loopback page evidence without clicking or collecting page text."""
import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import urlsplit

MEASURE = r"""selector => {
 const root=document.documentElement, issue={}, review={}, controls=[...document.querySelectorAll(
 'button,a[href],input:not([type=hidden]),[role=button],select,textarea')];
 const bump=(table,k)=>{table[k]=(table[k]||0)+1};
 const visible=e=>{let b=e.getBoundingClientRect(),style=getComputedStyle(e);
   return b.width>0&&b.height>0&&style.visibility==='visible'&&Number(style.opacity)>0};
 if(root.scrollWidth>root.clientWidth+1) bump(issue,'overflow');
 if(!root.lang) bump(issue,'missing-lang');
 if(!document.title.trim()) bump(issue,'missing-title');
 if(!document.querySelector('meta[name=viewport]')) bump(review,'missing-viewport');
 if(!document.querySelector('main,[role=main]')) bump(review,'missing-main');
 if(document.querySelectorAll('h1').length!==1) bump(review,'heading-structure');
 const ids=new Set();
 for(const el of document.querySelectorAll('[id]')){
   if(ids.has(el.id)) bump(issue,'duplicate-id');
   ids.add(el.id);
 }
 for(const img of document.images){
   if(!img.hasAttribute('alt')&&!img.hasAttribute('aria-hidden')) bump(review,'image-text-alternative');
   if(visible(img)&&img.complete&&img.currentSrc&&img.naturalWidth===0) bump(issue,'broken-image');
 }
 for(const el of controls.filter(visible)){
   const b=el.getBoundingClientRect();
   if(b.width<44||b.height<44) bump(review,'compact-target');
   if(el.matches('a[href="#"],a[href=""]')) bump(review,'unspecified-destination');
   const hasName=el.innerText?.trim()||el.getAttribute('aria-label')?.trim()||
     el.getAttribute('aria-labelledby')?.trim()||el.labels?.length||el.getAttribute('title')||
     el.querySelector('img[alt]:not([alt=""]),svg title')||el.matches('input[type=submit],input[type=button]');
   if(!hasName) bump(review,'missing-name');
 }
 let action=null;
 if(selector){
   const found=[...document.querySelectorAll(selector)].filter(visible);
   if(found.length!==1) bump(issue,'primary-missing-or-ambiguous');
   else{
     const el=found[0],b=el.getBoundingClientRect();
     const x=b.x+b.width/2,y=b.y+b.height/2;
     action=[b.x,b.y,b.width,b.height].map(Math.round);
     if(x<0||y<0||x>=innerWidth||y>=innerHeight) bump(review,'primary-offscreen');
     else if(!el.contains(document.elementFromPoint(x,y))) bump(issue,'primary-covered');
     if(el.matches(':disabled,[aria-disabled=true]')) bump(review,'primary-disabled');
   }
 }
 return {issue,review,action,overflowPx:Math.max(0,root.scrollWidth-root.clientWidth)};
}"""


def parse():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('url', help='http://127.0.0.1:PORT/route on a trusted local fixture server')
    p.add_argument('--out', required=True, type=Path, help='new private output folder')
    p.add_argument('--primary', help='CSS selector for one visible primary action')
    p.add_argument('--sizes', default='360x800,375x667,390x844,768x1024,1280x720,1440x900,844x390')
    p.add_argument('--reduced', action='store_true', help='also render prefers-reduced-motion')
    p.add_argument('--wait-ms', type=int, default=350)
    a = p.parse_args()
    if not re.fullmatch(r'http://127\.0\.0\.1:[1-9][0-9]{0,4}(/[a-zA-Z0-9/_.~-]*)?', a.url):
        p.error('Provide a numeric IPv4 loopback HTTP URL, explicit port, no query, credentials or fragment.')
    if int(a.url.split(':')[2].split('/')[0]) > 65535 or not 0 <= a.wait_ms <= 10000:
        p.error('Invalid port or wait time.')
    sizes = a.sizes.split(',')
    if not 1 <= len(sizes) <= 12 or len(set(sizes)) != len(sizes):
        p.error('Use 1 to 12 distinct sizes.')
    for size in sizes:
        if not re.fullmatch('[1-9][0-9]{2,3}x[1-9][0-9]{2,3}', size) or max(map(int,size.split('x'))) > 4096:
            p.error('Dimensions must be 100 to 4096 pixels.')
    a.sizes = sizes
    return a


def capture(browser, a, size, reduced):
    width, height = map(int, size.split('x'))
    context = browser.new_context(viewport={'width':width,'height':height}, has_touch=width<900,
        service_workers='block', accept_downloads=False, reduced_motion='reduce' if reduced else 'no-preference')
    permitted = urlsplit(a.url).netloc
    counts = Counter()
    def guard(route):
        req = route.request
        target = urlsplit(req.url)
        if (req.method in {'GET','HEAD'} and target.scheme=='http' and
                target.netloc==permitted and not req.redirected_from):
            route.continue_()
        else:
            counts['blocked'] += 1
            route.abort()
    def block_socket(ws):
        counts['blocked-websocket'] += 1
        ws.close()
    context.route('**/*',guard)
    context.route_web_socket('**/*',block_socket)
    page=context.new_page()
    page.on('console',lambda msg: counts.update(['console-error']) if msg.type=='error' else None)
    page.on('pageerror',lambda _:counts.update(['script-error']))
    page.on('requestfailed',lambda _:counts.update(['failed-request']))
    page.on('response',lambda res:counts.update(['http-error']) if res.status>=400 else None)
    page.set_default_timeout(15000)
    report={'size':size,'reducedMotion':reduced}
    try:
        response=page.goto(a.url, wait_until='domcontentloaded')
        if response is None or response.status not in range(200,300):
            counts['unexpected-page-status']+=1
        page.wait_for_function("!document.fonts || document.fonts.status==='loaded'")
        page.wait_for_timeout(a.wait_ms)
        report.update(page.evaluate(MEASURE, a.primary))
        name=size+('-reduced' if reduced else '')+'.png'
        page.screenshot(path=str(a.out/name),full_page=False,timeout=15000)
        report['capture']=name
    except Exception as exc:
        report['incomplete']=type(exc).__name__
    finally:
        context.close()
    counts.update(report.get('issue',{}))
    report['issue']=dict(counts)
    return report


def main():
    a=parse()
    try:
        from playwright.sync_api import sync_playwright
        a.out.mkdir(parents=True,exist_ok=False)
        with sync_playwright() as pw:
            browser=pw.chromium.launch(headless=True)
            reports=[capture(browser,a,size,reduce) for size in a.sizes
                     for reduce in ([False,True] if a.reduced else [False])]
            browser.close()
        (a.out/'report.json').write_text(json.dumps(reports,indent=2)+'\n',encoding='utf-8')
        for row in reports:
            print(row['size'],'reduced' if row['reducedMotion'] else 'standard',
                  'errors', row['issue'], 'review',row.get('review',{}),row.get('incomplete',''))
        if any(r.get('incomplete') for r in reports):
            return 2
        return int(any(r['issue'] for r in reports))
    except Exception as exc:
        print(type(exc).__name__, 'Capture unavailable. Check Playwright, Chromium and output directory.',file=sys.stderr)
        return 2


if __name__=='__main__':
    raise SystemExit(main())
