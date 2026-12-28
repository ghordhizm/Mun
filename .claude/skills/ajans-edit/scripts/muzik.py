#!/usr/bin/env python3
"""Viral/trend şarkı bul + indir. Kütüphane: /home/user/work/lib/viral/ (katalog.json)
  muzik.py charts [N]            -> Spotify TR günlük (kworb) listesini yazdırır (yükselenler önce)
  muzik.py get "Sanatçı - Şarkı"  -> SoundCloud tam şarkı (süre ≥90 sn, isim eşleşmeli), olmazsa Deezer/iTunes 30 sn önizleme
  muzik.py ig <reel_url> [isim]  -> Instagram reel'den sesi çeker (trend sesin orijinali; konuşma varsa dikkat)
  muzik.py list                  -> katalog
Neon etiketleri (mood, bpm, en iyi kısım) katalog.json'da 'neon' alanında.
"""
import sys, os, re, json, subprocess, urllib.request, urllib.parse, unicodedata
LIB = '/home/user/work/lib/viral'; os.makedirs(LIB, exist_ok=True)
CAT = f'{LIB}/katalog.json'
cat = json.load(open(CAT)) if os.path.exists(CAT) else {}
save = lambda: json.dump(cat, open(CAT, 'w'), ensure_ascii=False, indent=1)
UA = {'User-Agent': 'Mozilla/5.0'}
def get(url): return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=20).read()
def norm(s):
    s = unicodedata.normalize('NFKD', s.lower().replace('ı', 'i')); return re.sub(r'[^a-z0-9 ]', ' ', ''.join(c for c in s if not unicodedata.combining(c)))
def slug(s): return re.sub(r'\s+', '_', norm(s).strip())[:60]
def dur(f): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout or 0)

def charts(n=40):
    out = []
    h = get('https://kworb.net/spotify/country/tr_daily.html').decode()
    for r in re.findall(r'<tr>(.*?)</tr>', h, re.S)[1:]:
        td = re.findall(r'<td[^>]*>(.*?)</td>', r, re.S)
        if len(td) < 3: continue
        name = re.sub('<[^>]+>', '', td[2]).strip()
        out.append({'src': 'spotify_tr', 'pos': td[0], 'chg': td[1], 'name': name})
    sp = [x for x in out if x['src'] == 'spotify_tr'][:n]
    up = sorted(sp, key=lambda x: -int(x['chg'][1:]) if x['chg'].startswith('+') and x['chg'][1:].isdigit() else (-999 if x['chg'] == 'NEW' else 0))
    for x in up:
        have = '✓' if slug(x['name']) in cat else ' '
        print(f"{have} {x['src']:10} #{x['pos']:>3} {x['chg']:>5}  {x['name']}")

def fetch(q):
    k = slug(q); a, _, t = q.partition(' - ')
    # 1) SoundCloud tam şarkı — Deezer'daki orijinal süreye (±5 sn) uyan, remix/cover/edit olmayan aday
    base = re.sub(r'\s*\((speed up|sped up|slowed[^)]*|club mix|enstr[uü]mantal|instrumental)\)', '', q, flags=re.I)
    want = [w for w in ['speed', 'sped', 'slowed', 'remix', 'mix', 'enstrumantal', 'instrumental'] if w in norm(q)]
    ref = None
    try:
        d = json.loads(get('https://api.deezer.com/search?q=' + urllib.parse.quote(base.replace(' - ', ' ')) + '&limit=3'))['data']
        d = [x for x in d if norm(t.split('(')[0]).split()[0] in norm(x['title'])] or d
        ref = d[0]['duration'] if d and not want else None
    except Exception: pass
    BAD = ['cover', 'karaoke', 'enstrumantal', 'instrumental', '8d', 'nightcore', 'remix', 'bootleg', 'edit', 'mashup', 'live', 'canli', 'speed', 'sped', 'slowed', 'reverb', 'loop', 'accelerat', 'version', 'klip', 'video', 'tribute', '8 bit', '8bit', 'lyrics', 'dj ', 'mix']
    info = subprocess.run(['yt-dlp', '--flat-playlist', '-j', f'scsearch10:{base.replace(" - ", " ")}' + (' ' + ' '.join(want) if want else '')], capture_output=True, text=True).stdout.splitlines()
    cands = []
    for line in info:
        j = json.loads(line); title = norm(j.get('title', ''))
        dd = j.get('duration') or 0
        if dd < 90 or dd > 600: continue
        if t and norm(t.split('(')[0]).split()[0] not in title + ' ' + norm(j.get('uploader', '')): continue
        bad = [w for w in BAD if w in title and w.strip() not in want]
        if bad: continue
        if want and not any(w in title for w in want): continue
        score = abs(dd - ref) if ref else 0
        if ref and score > 5: continue
        cands.append((score, j))
    for _, j in sorted(cands, key=lambda x: x[0])[:1]:
        out = f'{LIB}/{k}.mp3'
        subprocess.run(['yt-dlp', '-x', '--audio-format', 'mp3', '--audio-quality', '0', '-o', f'{LIB}/{k}.%(ext)s', j['url']], capture_output=True, text=True)
        if os.path.exists(out):
            cat[k] = {'q': q, 'file': out, 'src': 'soundcloud', 'url': j['url'], 'title': j.get('title'), 'dur': round(dur(out), 1)}; save(); return cat[k]
    # 2) Deezer / iTunes 30 sn
    try:
        d = [x for x in json.loads(get('https://api.deezer.com/search?q=' + urllib.parse.quote(q.replace(' - ', ' ')) + '&limit=5'))['data'] if norm(a).split()[0] in norm(x['artist']['name']) and norm(t.split('(')[0]).split()[0] in norm(x['title'])][0]
        out = f'{LIB}/{k}_30s.mp3'; open(out, 'wb').write(get(d['preview']))
        cat[k] = {'q': q, 'file': out, 'src': 'deezer30', 'title': d['artist']['name'] + ' - ' + d['title'], 'dur': 30}; save(); return cat[k]
    except Exception: pass
    try:
        d = [x for x in json.loads(get('https://itunes.apple.com/search?country=TR&entity=song&limit=5&term=' + urllib.parse.quote(q.replace(' - ', ' '))))['results'] if norm(a).split()[0] in norm(x['artistName']) and norm(t.split('(')[0]).split()[0] in norm(x['trackName'])][0]
        out = f'{LIB}/{k}_30s.m4a'; open(out, 'wb').write(get(d['previewUrl']))
        cat[k] = {'q': q, 'file': out, 'src': 'itunes30', 'title': d['artistName'] + ' - ' + d['trackName'], 'dur': 30}; save(); return cat[k]
    except Exception: pass
    return None

def ig(url, name=None):
    k = slug(name or url.rstrip('/').split('/')[-1]); out = f'{LIB}/ig_{k}.mp3'
    subprocess.run(['yt-dlp', '-x', '--audio-format', 'mp3', '--audio-quality', '0', '-o', f'{LIB}/ig_{k}.%(ext)s', url], check=True)
    cat['ig_' + k] = {'q': name or url, 'file': out, 'src': 'instagram', 'url': url, 'dur': round(dur(out), 1)}; save(); return cat['ig_' + k]

if __name__ == '__main__':
    c = sys.argv[1] if len(sys.argv) > 1 else 'list'
    if c == 'charts': charts(int(sys.argv[2]) if len(sys.argv) > 2 else 40)
    elif c == 'get':
        for q in sys.argv[2:]:
            r = fetch(q); print(('OK ' + r['src'] + ' ' + str(r['dur']) + 's ' + r['file']) if r else 'BULUNAMADI ' + q)
    elif c == 'ig': print(ig(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None))
    else:
        for k, v in cat.items(): print(f"{v['src']:10} {v['dur']:>6} {v['q']}  {v.get('neon', {}).get('mood', '')}")
