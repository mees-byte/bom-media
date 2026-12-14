"""Clean an ElevenLabs narration without touching the speech itself (owner 2026-12-14: hiss in pauses).
Usage: python3 voice_clean.py <raw_concat.wav> <words.json> <out.mp3>
- raw_concat = the parts + silences exactly as in voice.mp3, but WITHOUT loudnorm (loudnorm lifts the noise floor in pauses ~10 dB)
- gain envelope from the word timestamps: 1.0 on speech (+80 ms pad, 60 ms fades), -35 dB in pauses
- lowpass 11.5 kHz (removes hiss band above the voice), then ONE linear gain to about -14 LUFS (loudnorm linear mode)"""
import json, subprocess, sys, numpy as np
src, wj, out = sys.argv[1:4]; sr = 44100
x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True).stdout, dtype=np.float32).copy()
W = json.load(open(wj))["words"]; env = np.full(len(x), 10 ** (-35 / 20), dtype=np.float32)
pad, fade = 0.08, 0.06
for w in W:
    a = max(0, int((w["start"] - pad) * sr)); b = min(len(x), int((w["end"] + pad) * sr)); env[a:b] = 1.0
# smooth transitions
k = int(fade * sr); kern = np.ones(k, dtype=np.float32) / k
env = np.convolve(env, kern, mode="same"); y = x * env
tmp = out + ".tmp.wav"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(sr), "-ac", "1", "-i", "-", tmp], input=y.astype(np.float32).tobytes(), check=True)
m = subprocess.run(["ffmpeg", "-hide_banner", "-i", tmp, "-af", "lowpass=f=11500,loudnorm=I=-14:TP=-1.5:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
j = json.loads(m[m.rindex("{"):m.rindex("}") + 1])
af = f"lowpass=f=11500,loudnorm=I=-14:TP=-1.5:linear=true:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-af", af, "-ar", "44100", "-b:a", "192k", out], check=True)
print("ok", out)
