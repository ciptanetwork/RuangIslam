"""typo_render.py - video tipografi bergerak untuk RuangIslam: latar alam/masjid + teks Arab berharakat + terjemah/caption per kata.

  python typo_render.py bg    scene.json out_bg.mp4          rakit latar dari klip/gambar (atau gradien brand) sepanjang dur
  python typo_render.py test  scene.json T out.png [bg.mp4]  satu frame di detik T (tanpa bg.mp4 dipakai warna brand)
  python typo_render.py video scene.json vo.wav out.mp4 [bg.mp4]   video final: latar + teks + suara
  python typo_render.py clean scene.json out.mp4 [bg.mp4]    master bersih: latar saja, tanpa teks dan tanpa suara

scene.json (path relatif terhadap lokasi scene.json):
  {"dur": 24.0, "fps": 30, "words": "words.json", "handle": "@ruangislam",
   "bg": [{"src": "masjid.mp4", "t0": 0, "t1": 12}, {"src": "alam.jpg", "t0": 12, "t1": 24}],      # opsional
   "segments": [{"sid": "S01", "kind": "hook"},                                                   # hook | isi | cta : teks dari words.json
                {"sid": "D01", "kind": "dalil", "arab": "...", "source": "QS. Al-Baqarah: 286"}]} # dalil: Arab + sumber + terjemah (dibaca narasi)
t0/t1 segmen opsional: default awal kata pertama - 0.15 s sampai akhir kata terakhir + 0.45 s.
words.json = format kit: {"dur": .., "words": [[sid, kata, mulai, selesai], ...]}. Ayat Arab tidak dibacakan suara AI: hanya ditampilkan.
Kontras dan palet mengikuti skills/ruangislam-video/BRAND.md.
"""
import json, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageChops

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1920
GREEN, BG_LIGHT, ACCENT = (0, 104, 54), (238, 255, 224), (1, 178, 92)       # #006836 #eeffe0 #01b25c
DEEP = (0, 45, 24); MX = 96; CY = 0.43                                       # margin samping; pusat blok teks (di atas zona UI bawah)
F = lambda n, s: ImageFont.truetype(os.path.join(os.environ.get('FONT_DIR', HERE), n), s)

def load(scene_path):
    sc = json.load(open(scene_path, encoding='utf8')); base = os.path.dirname(os.path.abspath(scene_path)); sc['_base'] = base
    sc.setdefault('fps', 30); sc.setdefault('handle', '@ruangislam')
    words = json.load(open(os.path.join(base, sc.get('words', 'words.json')), encoding='utf8'))['words']
    by = {}
    for w in words: by.setdefault(w[0], []).append(w)
    for s in sc['segments']:
        ws = by.get(s['sid'], []); s['words'] = ws
        if ws:
            s.setdefault('t0', max(0.0, ws[0][2] - 0.15)); s.setdefault('t1', ws[-1][3] + 0.45)
        assert 't0' in s and 't1' in s, f"segmen {s['sid']} tidak punya kata di words.json dan tidak punya t0/t1"
    sc.setdefault('dur', max(s['t1'] for s in sc['segments']) + 0.5)
    return sc

# ------------------------------------------------------------------ latar
def run(cmd): subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
def build_bg(sc, out):
    fps, base, parts = sc['fps'], sc['_base'], []
    items = sc.get('bg') or [{'src': None, 't0': 0, 't1': sc['dur']}]
    items[-1]['t1'] = max(items[-1]['t1'], sc['dur'])
    for k, it in enumerate(items):
        d = it['t1'] - it['t0']; p = os.path.join(os.path.dirname(os.path.abspath(out)), f'_bg{k}.mp4'); fade = f'fade=t=in:st=0:d=0.4,fade=t=out:st={d-0.4:.2f}:d=0.4'
        if it['src'] is None:
            run(['ffmpeg', '-y', '-f', 'lavfi', '-i', f'gradients=s={W}x{H}:c0=#002d18:c1=#006836:x0=540:y0=0:x1=540:y1={H}:speed=0.02:d={d}:r={fps}', '-vf', fade, '-pix_fmt', 'yuv420p', p])
        else:
            src = os.path.join(base, it['src'])
            if src.lower().endswith(('.jpg', '.jpeg', '.png', '.webp')):                     # gambar diam: zoom pelan (Ken Burns)
                vf = f'scale=2160:3840:force_original_aspect_ratio=increase,crop=2160:3840,zoompan=z=\'min(zoom+0.0005,1.18)\':x=\'iw/2-(iw/zoom/2)\':y=\'ih/2-(ih/zoom/2)\':d={int(d*fps)+1}:s={W}x{H}:fps={fps},{fade}'
                run(['ffmpeg', '-y', '-i', src, '-t', str(d), '-vf', vf, '-pix_fmt', 'yuv420p', p])
            else:                                                                           # klip video: ulang bila lebih pendek, tanpa audio
                vf = f'scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={fps},{fade}'
                run(['ffmpeg', '-y', '-stream_loop', '-1', '-i', src, '-t', str(d), '-an', '-vf', vf, '-pix_fmt', 'yuv420p', p])
        parts.append(p)
    lst = os.path.join(os.path.dirname(os.path.abspath(out)), '_bg.txt'); open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
    run(['ffmpeg', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', out])
    for p in parts + [lst]: os.remove(p)

def frames(path, n):                                                                          # baca frame RGB latar satu per satu
    pr = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', path, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    last = None
    for _ in range(n):
        b = pr.stdout.read(W * H * 3)
        if len(b) == W * H * 3: last = Image.frombytes('RGB', (W, H), b)
        yield last if last is not None else Image.new('RGB', (W, H), GREEN)
    pr.stdout.close(); pr.kill()

def tint():                                                                                   # lapisan hijau gelap agar teks terbaca + vinyet
    y = np.linspace(0, 1, H)[:, None]; x = np.linspace(-1, 1, W)[None, :]
    a = 0.50 + 0.22 * (np.abs(x) ** 2) * 0.5 + 0.18 * np.abs(y - 0.45)
    arr = np.zeros((H, W, 4), np.uint8); arr[..., :3] = DEEP; arr[..., 3] = np.clip(a * 255, 0, 255).astype(np.uint8)
    return Image.fromarray(arr, 'RGBA')

# ------------------------------------------------------------------ tata letak teks
def wrap(tokens, font, maxw, rtl=False):
    lines, cur = [], []
    for t in tokens:
        trial = cur + [t]; s = ' '.join(trial)
        if cur and font.getlength(s, direction='rtl' if rtl else None) > maxw: lines.append(cur); cur = [t]
        else: cur = trial
    if cur: lines.append(cur)
    return lines

def layout_words(words, font, maxw, lh):
    """posisi tiap kata Indonesia: [(indeks, x, y, teks, lebar)] per baris, rata tengah; kembalikan (daftar, tinggi)."""
    toks = [w[1] for w in words]; lines = wrap(toks, font, maxw); out, k, sp = [], 0, font.getlength(' ') * 1.7
    for li, ln in enumerate(lines):
        wl = [font.getlength(t) for t in ln]; tot = sum(wl) + sp * (len(ln) - 1); x = (W - tot) / 2
        for t, w in zip(ln, wl): out.append((k, x, li * lh, t, w)); x += w + sp; k += 1
    return out, len(lines) * lh

def render_segment(seg, t, sc):
    """lapisan RGBA teks untuk satu segmen pada waktu t (tanpa fade)."""
    L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L); ws = seg['words']; maxw = W - 2 * MX
    kind = seg.get('kind', 'isi'); size = {'hook': 84, 'isi': 70, 'cta': 70, 'dalil': 56}.get(kind, 70)
    fo = F('Poppins-SemiBold.ttf', size); lh = int(size * 1.42)
    pos, th = layout_words(ws, fo, maxw, lh) if ws else ([], 0)
    blocks = []
    if kind == 'dalil':
        fa = F('Amiri-Bold.ttf', 96); lines = wrap(seg['arab'].split(), fa, maxw, rtl=True); alh = int(96 * 1.75)
        blocks.append(('arab', lines, fa, alh, len(lines) * alh)); blocks.append(('gap', 50))
        blocks.append(('src', seg.get('source', ''), F('Poppins-Regular.ttf', 40), 60)); blocks.append(('gap', 44))
    total = sum(b[4] if b[0] == 'arab' else b[3] if b[0] == 'src' else b[1] for b in blocks) + th
    y = int(H * CY - total / 2); drift = int(26 * max(0.0, 1 - (t - seg['t0']) / 0.5))
    for b in blocks:
        if b[0] == 'arab':
            for ln in b[1]:
                s = ' '.join(ln); w = b[2].getlength(s, direction='rtl')
                d.text(((W - w) / 2, y + drift), s, font=b[2], fill=BG_LIGHT + (255,), direction='rtl', language='ar'); y += b[3]
        elif b[0] == 'src':
            w = b[2].getlength(b[1]); d.line([(W / 2 - 90, y - 8 + drift), (W / 2 + 90, y - 8 + drift)], fill=ACCENT + (255,), width=4)
            d.text(((W - w) / 2, y + 12 + drift), b[1], font=b[2], fill=(190, 255, 215, 255)); y += b[3]
        else: y += b[1]
    cur = max([i for i, w in enumerate(ws) if w[2] <= t], default=-1)
    for i, x, dy, txt, w in pos:
        yy = y + dy + drift; spoken = i <= cur
        if i == cur:
            d.rounded_rectangle([x - 10, yy + 6, x + w + 10, yy + lh - 8], radius=20, fill=ACCENT + (255,))
            d.text((x, yy), txt, font=fo, fill=DEEP + (255,))
        else: d.text((x, yy), txt, font=fo, fill=BG_LIGHT + ((255 if spoken else 120),))
    return L

def compose(bg, t, sc, tint_img, text=True):
    im = Image.alpha_composite(bg.convert('RGBA'), tint_img) if text else bg.convert('RGBA')
    if not text: return im.convert('RGB')
    for s in sc['segments']:
        if s['t0'] <= t < s['t1']:
            a = min(1.0, (t - s['t0']) / 0.3, (s['t1'] - t) / 0.3); L = render_segment(s, t, sc)
            L.putalpha(L.getchannel('A').point(lambda p: int(p * max(0.0, a)))); im = Image.alpha_composite(im, L)
    d = ImageDraw.Draw(im); f = F('Poppins-SemiBold.ttf', 38); w = f.getlength(sc['handle'])
    d.text(((W - w) / 2, 1500), sc['handle'], font=f, fill=BG_LIGHT + (200,))                  # merek (di atas zona UI bawah TikTok/IG)
    d.rectangle([0, H - 8, int(W * min(1.0, t / sc['dur'])), H], fill=ACCENT + (255,))          # bar progres
    return im.convert('RGB')

def encode(sc, bgpath, out, wav=None, text=True):
    n = int(round(sc['dur'] * sc['fps'])); ti = tint() if text else None
    cmd = ['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(sc['fps']), '-i', '-']
    if wav: cmd += ['-i', wav, '-map', '0:v', '-map', '1:a', '-c:a', 'aac', '-b:a', '192k', '-shortest']
    cmd += ['-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
            '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-movflags', '+faststart', out]            # matriks BT.709 eksplisit (hijau tidak menggelap)
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for k, bg in enumerate(frames(bgpath, n)): pr.stdin.write(compose(bg, k / sc['fps'], sc, ti, text).tobytes())
    pr.stdin.close(); pr.wait()

if __name__ == '__main__':
    a = sys.argv[1:]
    if len(a) < 3 or a[0] not in ('bg', 'test', 'video', 'clean'): sys.exit(__doc__)
    sc = load(a[1])
    if a[0] == 'bg': build_bg(sc, a[2])
    elif a[0] == 'test':
        bgp = a[4] if len(a) > 4 else None; t = float(a[2]); k = int(t * sc['fps'])
        bg = next(x for i, x in enumerate(frames(bgp, k + 1)) if i == k) if bgp else Image.new('RGB', (W, H), GREEN)
        compose(bg, t, sc, tint()).save(a[3])
    else:
        outp = a[3] if a[0] == 'video' else a[2]; bgp = (a[4] if len(a) > 4 else None) if a[0] == 'video' else (a[3] if len(a) > 3 else None)
        if not bgp: bgp = os.path.join(os.path.dirname(os.path.abspath(outp)), '_bg_master.mp4'); build_bg(sc, bgp)
        encode(sc, bgp, outp, wav=a[2] if a[0] == 'video' else None, text=a[0] == 'video')
