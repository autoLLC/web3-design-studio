# Inspect a local master

The [checker](../scripts/check_film.py) needs Python 3.10+, FFmpeg and ffprobe on PATH. Use trusted MP4, M4V or MOV input on local storage. It runs no installer. Use the skill directory as the working directory and point to your own media. Choose a new private folder for any extracted frames. Omit --stills for read-only checks.

```sh
python scripts/check_film.py ../review/demo.mp4 --size 1080x1080 --fps 30 --frames 300 --audio absent --shots references/demo-shots.json --stills ../review/new-stills
```

Replace the [example sheet](demo-shots.json) with the real timeline or omit --shots. For a voiced master, use --audio present --mix. The mix measurement decodes the first audio stream. No automatic mixing occurs.

- The sheet contains fps and an ordered array of shots. Each shot has integer start and stop frames, text, and hold measured in fully legible frames. Stop is exclusive. Continuous coverage starts at zero and ends at the decoded frame count.
- The tool counts video frames and decodes the first moving stream plus audio. It reports coded dimensions, average frame rate, size, codecs, duration and warnings. Review rotations and variable cadence manually. A sheet comparison assumes constant frame rate.
- Exit 0 indicates automatic checks found no requested mismatch. Inspect review notes for reading time, codecs, streams or audio. Exit 1 identifies a mismatch. Exit 2 means unavailable tools, malformed inputs, failed decoding or incomplete checks. Large files can exceed the five-minute per-process limit.
- Frame extraction includes the opening, last frame and adjacent cut frames. The checker cannot establish where edits actually occur, whether the hold is readable, whether rights were cleared or whether a claim is true. Review timing and motion on playback.

Current references include [ffprobe](https://ffmpeg.org/ffprobe.html) and [FFmpeg filters](https://ffmpeg.org/ffmpeg-filters.html).
