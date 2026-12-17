#!/usr/bin/env python3
"""Assemble a DC explainer reel from Arcads parts.

    python3 assemble.py spec.json out.mp4

spec.json:
  vo        voice-over audio (Arcads text-to-speech)
  fonts     directory holding Manrope-800.ttf / Manrope-600.ttf
  segments  [{src, in?, start, end, ai?, hook?}] laid end to end on the video
            clock; `in` is where to start reading the source, `ai` puts the
            "AI illustration" tag on a generated shot, `hook` is a title line
  captions  [[start, end, text], ...] phrase timings; each phrase is split
            into short cues spread by character count
  tail      optional {src, in, dur}: end card played after the voice ends
"""
import json, subprocess, sys, os, tempfile

W, H, FPS = 1080, 1920, 30


def run(cmd):
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)


def dur(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                          "-of", "csv=p=0", path], capture_output=True, text=True).stdout
    return float(out.strip())


def ts(t):
    h, r = divmod(t, 3600); m, s = divmod(r, 60)
    return f"{int(h)}:{int(m):02d}:{s:05.2f}"


def cues(captions, max_words=4):
    out = []
    for a, b, text in captions:
        words = text.split()
        chunks = [words[i:i + max_words] for i in range(0, len(words), max_words)]
        if len(chunks) > 1 and len(chunks[-1]) == 1:      # no orphan word
            last = chunks.pop()
            chunks[-1] += last
        total = sum(len(" ".join(c)) for c in chunks)
        t = a
        for c in chunks:
            s = " ".join(c)
            d = (b - a) * len(s) / total
            out.append((t, t + d, s)); t += d
    return out


def ass(spec, segs, path):
    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,DC Manrope ExtraBold,66,&H00FFFBFA,&H00FFFFFF,&H24241E1E,&H24241E1E,0,0,0,0,100,100,0,0,3,18,0,2,90,90,430,1
Style: Hook,DC Manrope ExtraBold,74,&H00FFFBFA,&H00FFFFFF,&H00FA8334,&H00FA8334,0,0,0,0,100,100,0,0,3,22,0,8,90,90,250,1
Style: Tag,DC Manrope SemiBold,30,&H40FFFBFA,&H00FFFFFF,&H80000000,&H80000000,0,0,0,0,100,100,0,0,3,8,0,9,60,60,120,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    lines = []
    for a, b, s in cues(spec["captions"]):
        lines.append(f"Dialogue: 1,{ts(a)},{ts(b)},Cap,,0,0,0,,{s}")
    for g in segs:
        if g.get("hook"):
            lines.append(f"Dialogue: 2,{ts(g['start'])},{ts(g['end'])},Hook,,0,0,0,,{g['hook']}")
        if g.get("ai"):
            lines.append(f"Dialogue: 2,{ts(g['start'])},{ts(g['end'])},Tag,,0,0,0,,AI illustration")
    open(path, "w").write(head + "\n".join(lines) + "\n")


def main(spec_path, out):
    spec = json.load(open(spec_path))
    tmp = tempfile.mkdtemp()
    parts = []
    segs = list(spec["segments"])
    tail = spec.get("tail")
    vo_len = dur(spec["vo"])
    for i, g in enumerate(segs + ([dict(tail, start=0, end=tail["dur"])] if tail else [])):
        want = g["end"] - g["start"]
        src_in = g.get("in", 0.0)
        have = dur(g["src"]) - src_in
        # stretch a short generated shot rather than freeze it; never past 1.35x
        speed = min(1.35, want / have) if have < want else 1.0
        vf = (f"setpts={speed:.4f}*(PTS-STARTPTS),scale={W}:{H}:force_original_aspect_ratio=increase,"
              f"crop={W}:{H},fps={FPS},tpad=stop_mode=clone:stop_duration=5,format=yuv420p")
        p = os.path.join(tmp, f"p{i:02d}.mp4")
        run(["ffmpeg", "-y", "-ss", f"{src_in}", "-i", g["src"], "-an", "-vf", vf,
             "-t", f"{want:.3f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", p])
        parts.append(p)
    lst = os.path.join(tmp, "list.txt")
    open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
    body = os.path.join(tmp, "body.mp4")
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", body])
    sub = os.path.join(tmp, "caps.ass")
    ass(spec, segs, sub)
    total = dur(body)
    run(["ffmpeg", "-y", "-i", body, "-i", spec["vo"],
         "-vf", f"ass={sub}:fontsdir={spec['fonts']}",
         "-af", f"apad=whole_dur={total:.3f},loudnorm=I=-14:TP=-1.5:LRA=11",
         "-map", "0:v", "-map", "1:a", "-t", f"{total:.3f}",
         "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p",
         "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-movflags", "+faststart", out])
    print(f"{out}  {total:.1f}s (voice {vo_len:.1f}s)")


if __name__ == "__main__":
    main(*sys.argv[1:3])
