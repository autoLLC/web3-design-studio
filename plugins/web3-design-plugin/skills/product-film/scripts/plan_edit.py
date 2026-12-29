"""Compile a private edit decision list to a shot sheet or spoken WebVTT on stdout."""
import argparse
from fractions import Fraction
import json
from math import ceil
from pathlib import Path
import sys


def require(condition, issue):
    if not condition:
        raise ValueError(issue)


def number(raw, label):
    require(type(raw) is int and 0 <= raw <= 86_400_000, label)
    return raw


def string(value, label, required=False):
    require(type(value) is str and len(value) < 500 and value == value.strip()
            and value.isprintable() and '-->' not in value, label)
    require(not required or value, label)
    return value


def stamp(ms):
    seconds, rest = divmod(ms, 1000)
    minutes, sec = divmod(seconds, 60)
    hours, minute = divmod(minutes, 60)
    return f'{hours:02d}:{minute:02d}:{sec:02d}.{rest:03d}'


def compile_plan(plan):
    fps = Fraction(str(plan['fps']))
    require(1 <= fps <= 240, 'fps outside 1–240')
    rows = plan['segments']
    require(type(rows) is list and 1 <= len(rows) <= 100, 'expected 1–100 segments')
    safe = plan['safePercent']
    require(type(safe) is list and len(safe) == 4 and
            all(type(n) is int and 0 <= n <= 100 for n in safe), 'bad safePercent')
    left, top, right, bottom = safe
    require(left < right and top < bottom, 'empty safe area')
    issues, notes, shots, ids = [], [], [], set()
    cues = ['WEBVTT', '']
    total = 0
    for i, shot in enumerate(rows, 1):
        prefix = f'segment {i} '
        ident = string(shot['id'], prefix + 'id', True)
        require(ident not in ids, prefix + 'duplicate id')
        ids.add(ident)
        start = round(total * fps / 1000)
        total += number(shot['durationMs'], prefix + 'duration')
        stop = round(total * fps / 1000)
        require(stop > start, prefix + 'shorter than a frame')
        entry = ceil(number(shot['inMs'], prefix + 'in') * fps / 1000)
        exit_frames = ceil(number(shot['outMs'], prefix + 'out') * fps / 1000)
        hold = stop - start - entry - exit_frames
        require(hold >= 0, prefix + 'overlapping transitions')
        title = string(shot['text'], prefix + 'text')
        source = string(shot['source'], prefix + 'source', True)
        bounds = shot['boundsPercent']
        require(type(bounds) is list and len(bounds) == 4 and
                all(type(n) is int and 0 <= n <= 100 for n in bounds), prefix + 'bounds')
        x, y, r, b = bounds
        require(x < r and y < b, prefix + 'empty bounds')
        if x < left or y < top or r > right or b > bottom:
            issues.append(prefix + 'subject or qualifier leaves safe area')
        words = len(title.split())
        if words > 8:
            notes.append(prefix + 'consider splitting overlay')
        if words and hold < ceil((12 + 3 * words) * fps / 10):
            notes.append(prefix + 'review reading time')
        event = {'id': ident, 'start': start, 'stop': stop, 'text': title, 'hold': hold,
                 'source': source, 'stableFrom': start + entry, 'stableUntil': stop - exit_frames}
        if 'syncMs' in shot:
            cue = round(number(shot['syncMs'], prefix + 'cue') * fps / 1000)
            event['cutMinusCueFrames'] = start - cue
            if abs(start - cue) > 2:
                notes.append(prefix + 'check intended cue offset')
        if 'speech' in shot:
            spoken = string(shot['speech'], prefix + 'speech', True)
            begin, end = [number(n, prefix + 'speech range') for n in shot['speechMs']]
            require(0 <= begin < end <= shot['durationMs'], prefix + 'speech crosses a cut')
            ms = total - shot['durationMs']
            safe_text = spoken.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
            cues.extend([stamp(ms + begin) + ' --> ' + stamp(ms + end), safe_text, ''])
        shots.append(event)
    require(total == number(plan['durationMs'], 'duration'), 'total duration differs from target')
    return {'fps': str(fps), 'frames': shots[-1]['stop'], 'shots': shots,
            'issues': issues, 'review': notes}, '\n'.join(cues) + '\n'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('plan', type=Path)
    parser.add_argument('--vtt', action='store_true', help='emit timed speech instead of JSON')
    args = parser.parse_args()
    require(args.plan.is_file() and args.plan.stat().st_size <= 1_000_000, 'expected small file')
    sheet, vtt = compile_plan(json.loads(args.plan.read_text(encoding='utf-8-sig')))
    if args.vtt:
        require('-->' in vtt, 'no timed speech')
        for item in sheet['issues'] + sheet['review']:
            print(item, file=sys.stderr)
        if not sheet['issues']:
            sys.stdout.buffer.write(vtt.encode('utf-8'))
    else:
        print(json.dumps(sheet, indent=2))
    return int(bool(sheet['issues']))


if __name__ == '__main__':
    try:
        raise SystemExit(main())
    except (OSError, TypeError, ValueError, KeyError, ArithmeticError, RecursionError) as exc:
        print('Incomplete plan. Check the input schema, frame coverage and local file.',
              type(exc).__name__, file=sys.stderr)
        raise SystemExit(2)
