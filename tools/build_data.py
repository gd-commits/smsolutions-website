"""Turn data/fabrics.json (edited in the admin) into the live site.

1. Every photo uploaded in the admin (assets/uploads/...) is resized and saved under the
   names the site uses: assets/fabrics/CODE.jpg (large) and CODE-t.jpg (thumbnail),
   colour options as CODE-1.jpg, CODE-2.jpg ...  No colour change, no sharpening.
2. js/fabrics-data.js is rewritten from the JSON (qualities with "Show on website" off are left out).
3. The pages (home, collection, product page) are rebuilt so counts, menus and lists stay correct.
Run from the repository root:  python tools/build_data.py
"""
import json, os, subprocess, sys
from PIL import Image, ImageOps

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
FAB = os.path.join(ROOT, 'assets', 'fabrics')
TYPES = ['Plains', 'Linens & sheers', 'Textures', 'Stripes & checks', 'Prints']


def local(p):
    p = (p or '').strip()
    if not p:
        return None
    p = p.split('?')[0].lstrip('/')
    full = os.path.join(ROOT, p)
    return full if os.path.isfile(full) else None


def save_pair(src, name):
    """Large image (max 1500 px, 4:5 crop) and 560 px thumbnail, true colour."""
    im = Image.open(src)
    im = ImageOps.exif_transpose(im)
    icc = im.info.get('icc_profile')
    im = im.convert('RGB')
    w, h = im.size
    tw, th = (w, int(w * 5 / 4)) if w * 5 / 4 <= h else (int(h * 4 / 5), h)
    im = im.crop(((w - tw) // 2, (h - th) // 2, (w - tw) // 2 + tw, (h - th) // 2 + th))
    big = im.copy()
    big.thumbnail((1200, 1500), Image.LANCZOS)
    kw = {'icc_profile': icc} if icc else {}
    big.save(os.path.join(FAB, name + '.jpg'), quality=93, subsampling=0, **kw)
    t = im.copy()
    t.thumbnail((560, 700), Image.LANCZOS)
    t.save(os.path.join(FAB, name + '-t.jpg'), quality=90, **kw)
    return big.size


def main():
    data = json.load(open(os.path.join(ROOT, 'data', 'fabrics.json'), encoding='utf-8'))
    out, seen, changed, done = [], set(), False, []
    for f in data['fabrics']:
        code = (f.get('code') or '').strip().upper()
        if not code or code in seen:
            continue
        seen.add(code)
        f['code'] = code
        if f.get('type') not in TYPES:
            f['type'] = 'Plains'
        src = local(f.get('photo'))
        if src:
            f['w'], f['h'] = save_pair(src, code)
            done.append(src)
            f.pop('img', None)
            f['photo'] = ''
            changed = True
        for i, w in enumerate(f.get('ways') or [], 1):
            s = local(w.get('photo'))
            if s:
                save_pair(s, f'{code}-{i}')
                done.append(s)
                w['img'] = f'{code}-{i}'
                for k in ('fx', 'fy', 'src'):
                    w.pop(k, None)
                w['photo'] = ''
                changed = True
            w.setdefault('hex', '#cccccc')
        if not os.path.isfile(os.path.join(FAB, (f.get('img') or code) + '-t.jpg')):
            print(f'warning: {code} has no photo yet, it is hidden until one is uploaded')
            continue
        f.setdefault('w', 1200); f.setdefault('h', 1500)
        f['gsm'] = int(f['gsm']) if str(f.get('gsm') or '').strip().isdigit() else (f.get('gsm') or 0)
        f.setdefault('fam', f['type']); f.setdefault('uses', []); f.setdefault('tone', [])
        f.setdefault('desc', f.get('use', '')); f['ok'] = True
        f['cr'] = bool(f.get('cr'))
        if f.get('show', True):
            pub = {k: v for k, v in f.items() if k not in ('photo', 'show')}
            pub['ways'] = [{k: v for k, v in w.items() if k != 'photo'} for w in f.get('ways') or []]
            out.append(pub)
    if changed:   # clear the processed upload paths so photos are not processed twice
        json.dump(data, open(os.path.join(ROOT, 'data', 'fabrics.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    for p in set(done):
        if os.sep + 'uploads' + os.sep in p:
            os.remove(p)
    out.sort(key=lambda f: f['code'])
    with open(os.path.join(ROOT, 'js', 'fabrics-data.js'), 'w', encoding='utf-8') as fh:
        fh.write('window.SMS_FABRICS = ' + json.dumps(out, indent=1, ensure_ascii=False) + ';\n')
    print(f'{len(out)} qualities written')
    for s in ('build.py', 'services.py', 'thanks.py'):
        subprocess.run([sys.executable, os.path.join(ROOT, 'tools', 'site', s)], check=True, cwd=ROOT)


if __name__ == '__main__':
    main()
