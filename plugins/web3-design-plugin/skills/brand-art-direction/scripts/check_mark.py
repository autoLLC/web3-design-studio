"""Local conservative preflight for simple monochrome SVG mark candidates. Does not render."""
from pathlib import Path
import argparse, json, math, re, sys
import xml.etree.ElementTree as ET

SVG = 'http://www.w3.org/2000/svg'
SHAPES = {'path', 'rect', 'circle', 'ellipse', 'polygon', 'polyline', 'line'}
SAFE = {'svg', 'g', 'title', 'desc'} | SHAPES
ATTRS = set("viewBox width height fill stroke stroke-width stroke-linejoin stroke-linecap fill-rule clip-rule opacity fill-opacity stroke-opacity d transform x y cx cy r rx ry x1 x2 y1 y2 points role aria-label aria-hidden aria-labelledby id preserveAspectRatio".split())

def inspect(raw):
    if len(raw)>512000:
        return ['Use an optimized vector under 512 KB.'], []
    try:
        source = raw.decode('utf-8-sig')
        if re.search(r'<!\s*(?:DOCTYPE|ENTITY)|<\?(?!xml\s)',source,re.I):
            return ['Remove declarations, entities and processing instructions.'], []
        root = ET.fromstring(source)
    except (UnicodeError, ET.ParseError, ValueError):
        return ['Expected well-formed UTF-8 SVG.'], []
    errors, warnings, paints = set(), set(), set()
    if root.tag != '{'+SVG+'}svg':
        errors.add('Expected an SVG root with the standard namespace.')
    try:
        bounds=list(map(float,root.get('viewBox','').replace(',',' ').split()))
        if len(bounds)!=4 or not all(math.isfinite(x) for x in bounds) or min(bounds[2:])<=0:
            raise ValueError
        if bounds[2]!=bounds[3]:
            warnings.add('Inspect a square avatar crop.')
    except ValueError:
        errors.add('Provide a finite viewBox with positive width and height.')
    if any(k in root.attrib for k in ['width','height']):
        warnings.add('Prefer a scalable master without fixed dimensions.')
    count=0
    for el in root.iter():
        kind=el.tag.removeprefix('{'+SVG+'}')
        if kind not in SAFE or (kind=='svg' and el is not root):
            errors.add('Only a single root, basic geometry, groups and descriptive text are supported.')
        if kind in SHAPES:
            count+=1
        if kind=='path' and not el.get('d','').strip():
            errors.add('A path has no geometry.')
        for k,v in el.attrib.items():
            if k not in ATTRS or re.search(r'url\s*\(|https?:|data:|javascript:|file:',v,re.I):
                errors.add('Remove unsupported attributes, styles, scripts and references.')
            if k in ('fill','stroke') and v.lower()!='none':
                if not re.fullmatch(r'(?:#[a-f0-9]{3}(?:[a-f0-9]{3})?|[a-z]+)',v,re.I):
                    errors.add('Use a simple color or currentColor for a base mark.')
                paints.add(v.lower())
    if not count:
        errors.add('No supported shape found.')
    if count>4:
        warnings.add('Inspect fine details at 16 pixels.')
    if len(paints)>1:
        warnings.add('Prepare a single-ink fallback.')
    return sorted(errors),sorted(warnings)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('files',type=Path,nargs='+')
    failed=False
    for i,p in enumerate(parser.parse_args().files,1):
        try:
            if not p.is_file() or p.suffix.lower()!='.svg':
                raise OSError
            with p.open('rb') as f:
                errors,warnings=inspect(f.read(512001))
        except OSError:
            errors,warnings=['Unreadable SVG file.'],[]
        failed|=bool(errors)
        print(json.dumps({'candidate':i,'errors':errors,'warnings':warnings}))
    return int(failed)
if __name__=='__main__':
    sys.exit(main())
