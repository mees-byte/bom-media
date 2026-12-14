"""Owner-approved voice cleanup ("filter D", 2026-12-14).
usage: python3 voice_denoise.py raw_concat.wav out.wav [gain_db=8.4]
noisereduce (non-stationary, prop 0.85) -> lowpass 11.5k / highpass 70 -> linear gain -> limiter only on rare peaks.
No compressor, no loudnorm, no music."""
import sys, subprocess, wave, numpy as np, noisereduce as nr
src, out = sys.argv[1], sys.argv[2]; g = sys.argv[3] if len(sys.argv) > 3 else "8.4"
subprocess.run(["ffmpeg","-y","-v","error","-i",src,"-ac","1","-ar","48000","/tmp/_vd_in.wav"],check=True)
w=wave.open("/tmp/_vd_in.wav");sr=w.getframerate();y=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float32)/32768
z=nr.reduce_noise(y=y,sr=sr,stationary=False,prop_decrease=0.85,n_fft=2048)
o=wave.open("/tmp/_vd_nr.wav","wb");o.setnchannels(1);o.setsampwidth(2);o.setframerate(sr);o.writeframes((np.clip(z,-1,1)*32767).astype(np.int16).tobytes());o.close()
subprocess.run(["ffmpeg","-y","-v","error","-i","/tmp/_vd_nr.wav","-af",f"lowpass=f=11500,highpass=f=70,volume={g}dB,alimiter=limit=0.89:attack=1:release=20:level=disabled","-ar","48000",out],check=True)
