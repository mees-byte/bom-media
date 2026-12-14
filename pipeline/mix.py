#!/usr/bin/env python3
"""Join rendered scenes + 1s thumbnail intro, mix voice/music/sfx, write VIDEO_DIR/VIDEO.mp4.
Usage: VIDEO_DIR=work python3 pipeline/render.py render 2 && VIDEO_DIR=work python3 pipeline/mix.py <thumbnail.png> [music.mp3]"""
import os, subprocess, sys
PIPE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.environ.get("VIDEO_DIR", "."))
thumb = sys.argv[1]
music = sys.argv[2] if len(sys.argv) > 2 else os.path.join(PIPE, "assets", "music.mp3")
os.chdir(ROOT)
run = lambda c: subprocess.run(c, check=True)
lst = subprocess.run(["python3", os.path.join(PIPE, "render.py"), "list"], capture_output=True, text=True, env=dict(os.environ, VIDEO_DIR=ROOT), check=True).stdout
S = [l.split() for l in lst.strip().splitlines()]
run(["ffmpeg", "-y", "-v", "error", "-loop", "1", "-framerate", "30", "-i", thumb, "-vf",
     "scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,format=yuv420p,trim=duration=1.0",
     "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-r", "30", "scenes/intro.mp4"])
INTRO = float(os.environ.get("INTRO", "1.0"))   # 0 = no still-thumbnail intro (STYLE 2026-12-07: open with tension)
with open("concat_full.txt", "w") as f:
    if INTRO > 0: f.write("file 'scenes/intro.mp4'\n")
    for i in range(len(S)): f.write(f"file 'scenes/s{i:03d}.mp4'\n")
run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", "concat_full.txt", "-c", "copy", "video_noaudio.mp4"])
D = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", "video_noaudio.mp4"], capture_output=True, text=True).stdout)
off = INTRO
ch = [float(s[2]) + off for s in S if s[1] == "chapter"]
cuts = [float(s[2]) + off for s in S if s[1] != "chapter"][1:]
im = []
for s in S:
    t = float(s[2]) + off
    if s[1] == "count": im.append(t + 1.35)
    if s[1] == "offer": im.append(t + 1.3)
    if s[1] == "bonus": im.append(t + 1.0)
    if s[1] == "checkmate": im.append(t + 0.9)
if os.path.exists("sfx_times.json"):   # impacts requested by scenes (e.g. headline slams), times on the voice clock
    import json as _j; im += [x + off for x in _j.load(open("sfx_times.json"))]
twist = ch[len(ch) // 2] if ch else D / 2
A = os.path.join(PIPE, "assets")
inputs = ["-i", "video_noaudio.mp4", "-i", "voice.mp3", "-stream_loop", "2", "-i", music]
fc = [f"[1:a]adelay={int(INTRO*1000)}|{int(INTRO*1000)},apad=whole_dur={D},asplit=2[v][vsc]",
      f"[2:a]atrim=0:{D},volume=0.24,volume='if(between(t,{twist-0.2},{twist+2.2}),0.15,1)':eval=frame,afade=t=in:d=0.5,afade=t=out:st={D-3}:d=3[m0]",
      "[m0][vsc]sidechaincompress=threshold=0.04:ratio=6:attack=20:release=400[m]"]
mix = []; k = 3
# no whoosh on cuts/chapters (owner request 2026-11-04); only impacts on big numbers
for t, vol, f in [(x, float(os.environ.get("IMPACT_VOL", "0.22")), "impact") for x in im]:
    inputs += ["-i", os.path.join(A, f + ".mp3")]
    ms = max(0, int(t * 1000 - (200 if f == "whoosh" else 0)))
    fc.append(f"[{k}:a]volume={vol},adelay={ms}|{ms}[x{k}]"); mix.append(f"[x{k}]"); k += 1
if os.path.exists("sfx.wav") and os.environ.get("SFX", "1") != "0":   # light attention SFX from pipeline/sfx.py
    inputs += ["-i", "sfx.wav"]
    fc.append(f"[{k}:a]volume={os.environ.get('SFX_VOL', '0.55')},apad=whole_dur={D}[x{k}]"); mix.append(f"[x{k}]"); k += 1
# 2026-12-14: the old chain (dynamic loudnorm + 2 dB + alimiter) clipped the mix (peaks >0 dBFS, ~78k limited samples)
# = the "ruis"/distortion the owner heard. Now: plain mix -> measure -> ONE linear gain to -14 LUFS, capped at -1.5 dBTP.
fc.append("[v][m]" + "".join(mix) + f"amix=inputs={2+len(mix)}:normalize=0:duration=first[a]")
run(["ffmpeg", "-y", "-v", "error"] + inputs + ["-filter_complex", ";".join(fc), "-map", "[a]", "-c:a", "pcm_f32le", "-ar", "48000", "mix_raw.wav"])
import json as _js
m = subprocess.run(["ffmpeg", "-hide_banner", "-i", "mix_raw.wav", "-af", "loudnorm=I=-14:TP=-1.5:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
j = _js.loads(m[m.rindex("{"):m.rindex("}") + 1]); gain = -14.5 - float(j["input_i"])   # linear gain to -14.5 LUFS; rare peaks caught by a transparent safety limiter
print("mix I", j["input_i"], "TP", j["input_tp"], "-> gain", round(gain, 2), "dB")
run(["ffmpeg", "-y", "-v", "error", "-i", "video_noaudio.mp4", "-i", "mix_raw.wav", "-filter_complex", f"[1:a]volume={gain:.2f}dB,alimiter=limit=0.84:attack=1:release=60:level=false[a]", "-map", "0:v", "-map", "[a]", "-c:v", "copy",
     "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-shortest", "-movflags", "+faststart", "VIDEO.mp4"])
print("VIDEO.mp4", D, "s; chapters at", [round(c) for c in ch])
