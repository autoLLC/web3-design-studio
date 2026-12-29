"""Inspect a local MP4 or MOV, validate shot timing, decode and optionally export review frames."""
import argparse
from fractions import Fraction
import json
from math import ceil
from pathlib import Path
import re
import subprocess
import sys


def positive(s):
    if int(s)<=0:
        raise argparse.ArgumentTypeError('Positive integer required.')
    return int(s)


def inspect_shots(path, count, fps, issues, notes):
    sheet=json.loads(path.read_text(encoding='utf-8'))
    if not isinstance(sheet['shots'],list) or not 1<=len(sheet['shots'])<=100:
        raise ValueError('shot count')
    if abs(float(Fraction(str(sheet['fps']))-fps))>0.001:
        issues.append('timeline-rate-mismatch')
    cursor=0
    cuts=set()
    for index,shot in enumerate(sheet['shots']):
        start,stop,hold=shot['start'],shot['stop'],shot['hold']
        if not all(type(v) is int for v in (start,stop,hold)) or not isinstance(shot['text'],str):
            raise ValueError('shot data')
        if start!=cursor or not 0<=start<stop<=count or not 0<=hold<=stop-start:
            issues.append(f'shot-{index+1}-invalid-range-or-gap')
        if start>0:
            cuts.update([start-1,start])
        words=shot['text'].split()
        if words and hold < ceil((12+3*len(words))*fps/10):
            notes.append(f'shot-{index+1}-check-reading-time')
        if len(words)>8:
            notes.append(f'shot-{index+1}-check-density')
        cursor=stop
    if cursor!=count:
        issues.append('timeline-length-mismatch')
    return cuts


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('file',type=Path)
    p.add_argument('--size',help='e.g. 1080x1920')
    p.add_argument('--fps',help='e.g. 30 or 30000/1001')
    p.add_argument('--frames',type=positive)
    p.add_argument('--audio',choices=['absent','present','either'],default='either')
    p.add_argument('--shots',type=Path,help='cut sheet JSON with exclusive stop frames')
    p.add_argument('--stills',type=Path,help='new output folder for cut boundaries and endpoints')
    p.add_argument('--mix',action='store_true',help='report first audio stream integrated LUFS and true peak')
    a=p.parse_args()
    if a.size and not re.fullmatch('[1-9][0-9]*x[1-9][0-9]*',a.size):
        p.error('Expected WIDTHxHEIGHT.')
    if a.stills and a.stills.exists():
        p.error('Choose an unused folder for frames.')
    if not a.file.is_file() or a.file.suffix.lower() not in {'.mp4','.mov','.m4v'}:
        p.error('Supply an existing local MP4, M4V or MOV.')
    source=['-protocol_whitelist','file','-f','mov','-i',str(a.file.resolve())]
    def run(cmd):
        return subprocess.run(cmd,capture_output=True,text=True,encoding='utf-8',
                              errors='replace',check=True,timeout=300)
    probe=run(['ffprobe','-v','error','-count_frames','-show_entries',
        'stream=codec_name,codec_type,width,height,duration,pix_fmt,avg_frame_rate,nb_read_frames:stream_disposition=attached_pic:stream_side_data=rotation',
        '-of','json',*source])
    streams=json.loads(probe.stdout)['streams']
    videos=[s for s in streams if s['codec_type']=='video' and not s.get('disposition',{}).get('attached_pic')]
    audio=[s for s in streams if s['codec_type']=='audio']
    if not videos:
        raise ValueError('no video')
    v=videos[0]
    framecount=int(v['nb_read_frames'])
    fps=Fraction(v['avg_frame_rate'])
    if framecount<1 or fps<=0:
        raise ValueError('invalid video timing')
    size=f"{v['width']}x{v['height']}"
    issues=[]
    notes=[]
    if a.size and a.size!=size:
        issues.append('size')
    if a.frames and a.frames!=framecount:
        issues.append('frames')
    if a.fps and abs(float(fps-Fraction(a.fps)))>0.001:
        issues.append('frame-rate')
    if (a.audio=='absent' and audio) or (a.audio=='present' and not audio):
        issues.append('audio-state')
    if len(videos)!=1 or len(audio)>1:
        notes.append('inspect-extra-streams')
    if any(side.get('rotation') for side in v.get('side_data_list',[])):
        notes.append('rotation-metadata-size-is-coded')
    if v.get('codec_name')!='h264' or v.get('pix_fmt')!='yuv420p':
        notes.append('check-target-codec')
    picks={0,framecount-1}
    if a.shots:
        picks.update(inspect_shots(a.shots,framecount,fps,issues,notes))
    ff=['ffmpeg','-nostdin','-v','error','-xerror',*source]
    run([*ff,'-map','0:V:0','-map','0:a?','-f','null','-'])
    report={'frames':framecount,'fps':str(fps),'size':size,'seconds':float(v.get('duration',framecount/fps)),
            'bytes':a.file.stat().st_size,'video':v['codec_name'],'pixelFormat':v.get('pix_fmt'),
            'audio':[s['codec_name'] for s in audio],'issues':issues,'review':notes}
    if a.mix:
        if not audio:
            issues.append('missing-mix')
        else:
            result=run(['ffmpeg','-nostdin','-v','info','-xerror',*source,'-map','0:a:0',
                        '-af','loudnorm=I=-14:TP=-1:print_format=json','-f','null','-'])
            loudness=json.loads(result.stderr[result.stderr.rfind('{'):result.stderr.rfind('}')+1])
            report.update(lufs=loudness['input_i'],truePeak=loudness['input_tp'])
            if abs(float(loudness['input_i'])+14)>1 or float(loudness['input_tp'])>-1:
                notes.append('review-loudness-or-peak')
    if a.stills and not issues:
        a.stills.mkdir(parents=True,exist_ok=False)
        frames=sorted(picks)
        select='+'.join(f'eq(n\\,{n})' for n in frames)
        run([*ff,'-n','-map','0:V:0','-vf','select='+select,'-fps_mode','vfr',
             str(a.stills.resolve()/'review-%04d.png')])
        for i,n in enumerate(frames,1):
            (a.stills/f'review-{i:04d}.png').rename(a.stills/f'{n:06d}.png')
        report['extracted']=frames
    print(json.dumps(report,indent=2))
    return int(bool(issues))


if __name__=='__main__':
    try:
        raise SystemExit(main())
    except (OSError,ValueError,TypeError,KeyError,ArithmeticError,subprocess.SubprocessError) as exc:
        print(type(exc).__name__, 'Incomplete check. Verify local media, cut sheet, output folder and FFmpeg tools.',file=sys.stderr)
        raise SystemExit(2)
