#!/usr/bin/env python3
"""Reels teslim öncesi kontrol. Kullanım: python3 qa.py video.mp4 [outro_baslangic_sn]
Çıktı: kısa rapor + <video>_qa.jpg (güvenli alan çizgili 8 kare).
Kontroller: çözünürlük/fps, LUFS (-14 hedef) + true peak (≤ -1), clipping,
ilk 3 sn hareket, 1.5 sn'den uzun donuk plan, sessiz boşluk (>0.8 sn, outro hariç)."""
import sys, subprocess, json, re, os, numpy as np
f = sys.argv[1]; outro = float(sys.argv[2]) if len(sys.argv) > 2 else None
pr = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', f], capture_output=True, text=True).stdout)
v = next(s for s in pr['streams'] if s['codec_type'] == 'video'); dur = float(pr['format']['duration'])
W, Hh = int(v['width']), int(v['height']); fps = eval(v['r_frame_rate'])
rep = [f"{W}x{Hh} {fps:.0f}fps {dur:.1f}sn"]
if (W, Hh) not in [(1080, 1920), (2160, 3840)]: rep.append('! çözünürlük 1080x1920 değil')
# ses
a = subprocess.run(['ffmpeg', '-hide_banner', '-i', f, '-af', 'loudnorm=I=-14:TP=-1:print_format=json,astats=metadata=0', '-f', 'null', '-'], capture_output=True, text=True).stderr
m = re.search(r'\{[^{}]*"input_i"[^{}]*\}', a, re.S)
if m:
    L = json.loads(m.group(0)); I, TP = float(L['input_i']), float(L['input_tp'])
    rep.append(f"ses {I:.1f} LUFS, peak {TP:.1f} dBTP")
    if abs(I + 14) > 1.5: rep.append(f'! LUFS hedef -14 (fark {I+14:+.1f})')
    if TP > -1: rep.append('! peak -1 dBTP üstü (clipping riski)')
# sessizlik
sil = subprocess.run(['ffmpeg', '-hide_banner', '-i', f, '-af', 'silencedetect=n=-45dB:d=0.8', '-f', 'null', '-'], capture_output=True, text=True).stderr
for s, e in re.findall(r'silence_start: ([\d.]+).*?silence_end: ([\d.]+)', sil, re.S):
    s, e = float(s), float(e)
    if outro and s >= outro - 0.2: continue
    rep.append(f'! sessiz {s:.1f}-{e:.1f}')
# hareket (10 fps, 64x114 gri)
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-vf', 'fps=10,scale=64:114,format=gray', '-f', 'rawvideo', '-'], capture_output=True).stdout
fr = np.frombuffer(raw, np.uint8).reshape(-1, 114, 64).astype(np.float32)
d = np.abs(np.diff(fr, axis=0)).mean(axis=(1, 2))
lim = int((outro if outro else dur) * 10)
first3 = d[:30].mean() if len(d) >= 30 else d.mean()
rep.append(f'ilk 3sn hareket {first3:.1f}' + ('  ! düşük (statik açılış)' if first3 < 1.5 else ''))
run = 0
for i, x in enumerate(d[:lim]):
    run = run + 1 if x < 0.6 else 0
    if run == 15: rep.append(f'! donuk plan ~{(i-14)/10:.1f}sn (1.5sn+)')
# kare sheet + güvenli alan
out = os.path.splitext(f)[0] + '_qa.jpg'
n = 8; ts = [dur * (k + 0.5) / n for k in range(n)]
sc = W / 1080
box = f"drawbox=x={int(65*sc)}:y={int(269*sc)}:w={int(885*sc)}:h={int(979*sc)}:color=lime@0.7:t={int(4*sc)},drawbox=x=0:y={int(240*sc)}:w={W}:h={int(1440*sc)}:color=yellow@0.6:t={int(3*sc)}"
ins = []; [ins.extend(['-ss', f'{t:.2f}', '-i', f]) for t in ts]
fc = ''.join(f'[{k}:v]trim=end_frame=1,{box},scale=270:480,drawtext=text={ts[k]:.1f}:x=8:y=8:fontsize=26:fontcolor=white:box=1:boxcolor=black@0.6[v{k}];' for k in range(n))
fc += ''.join(f'[v{k}]' for k in range(n)) + f'hstack={n}[o]'
subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', fc, '-map', '[o]', '-frames:v', '1', out])
print('\n'.join(rep)); print('sheet:', out)
