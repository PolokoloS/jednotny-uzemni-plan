#!/usr/bin/env python3
"""Jednotný standard z balíčku dat územního plánu (DUP_<kód>_*.zip), když mapová služba NGÚP není veřejná.

Od listopadu 2026 chce mapová služba NGÚP token a balíčky v evidenci NGÚP nejdou stáhnout. Některá města ale
zveřejňují balíček úplného znění v jednotném standardu na svém webu (Liberec: docs.liberec.cz). Skript z něj
přes HTTP Range vytáhne jen plochy s rozdílným způsobem využití (`Data/PlochyRZV_p.*`), převede je do Web Mercatoru
a zapíše kompaktní soubor `data/js/<kód obce>.json`, který appka načte jako plochy obce s plným výkladem.

Spuštění: python scripts/js_obec.py <kód obce> <URL balíčku ZIP> [--pole]   (--pole jen vypíše pole tabulky ploch)
Potřebuje pyproj (jako vykresy.py). Shapefile a DBF čte sám, bez dalších knihoven.
"""
import io, json, math, os, struct, sys, urllib.request, zipfile

from pyproj import Transformer

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = 'Mozilla/5.0 (jednotny standard; Jednotny uzemni plan)'
# stejná definice S-JTSK jako v appce a ve vykresy.py
KROVAK = ('+proj=krovak +lat_0=49.5 +lon_0=24.83333333333333 +alpha=30.28813972222222 +k=0.9999 +x_0=0 +y_0=0 '
          '+ellps=bessel +towgs84=570.8,85.7,462.8,4.998,1.587,5.261,3.56 +units=m +no_defs')
T = Transformer.from_crs(KROVAK, 'EPSG:3857', always_xy=True)


class RangeFile(io.RawIOBase):
    """Soubor na webu čtený po kouscích (HTTP Range), aby šel ze ZIPu vybrat jeden soubor bez stažení celku."""
    def __init__(self, url):
        self.url, self.pos = url, 0
        with urllib.request.urlopen(urllib.request.Request(url, method='HEAD', headers={'User-Agent': UA}), timeout=60) as r:
            self.size = int(r.headers['Content-Length'])

    def seekable(self): return True
    def readable(self): return True
    def tell(self): return self.pos

    def seek(self, off, whence=0):
        self.pos = off if whence == 0 else self.pos + off if whence == 1 else self.size + off
        return self.pos

    def readinto(self, b):
        if self.pos >= self.size or not len(b):
            return 0
        end = min(self.size, self.pos + len(b)) - 1
        req = urllib.request.Request(self.url, headers={'User-Agent': UA, 'Range': f'bytes={self.pos}-{end}'})
        with urllib.request.urlopen(req, timeout=300) as r:
            d = r.read()
        b[:len(d)] = d
        self.pos += len(d)
        return len(d)


def read_dbf(data, enc):
    n, hlen, rlen = struct.unpack('<IHH', data[4:12])
    fields, off = [], 32
    while data[off] != 0x0D:
        name = data[off:off + 11].split(b'\0')[0].decode('ascii', 'replace')
        fields.append((name, chr(data[off + 11]), data[off + 16]))
        off += 32
    rows = []
    for i in range(n):
        rec = data[hlen + i * rlen: hlen + (i + 1) * rlen]
        if rec[:1] == b'*':
            rows.append(None); continue
        p, row = 1, {}
        for name, typ, size in fields:
            v = rec[p:p + size].decode(enc, 'replace').strip()
            p += size
            row[name] = (float(v) if '.' in v else int(v)) if typ in 'NF' and v not in ('', '*' * size) else (v or None)
        rows.append(row)
    return fields, rows


def read_shp(data):
    """Mnohoúhelníky (typ 5, 15, 25) jako seznamy kroužků [[x, y], ...]."""
    out, off = [], 100
    while off < len(data):
        _, clen = struct.unpack('>ii', data[off:off + 8])
        rec = data[off + 8: off + 8 + clen * 2]
        off += 8 + clen * 2
        st = struct.unpack('<i', rec[:4])[0]
        if st == 0:
            out.append(None); continue
        nparts, npts = struct.unpack('<ii', rec[36:44])
        parts = list(struct.unpack(f'<{nparts}i', rec[44:44 + 4 * nparts])) + [npts]
        pts = struct.unpack(f'<{2 * npts}d', rec[44 + 4 * nparts: 44 + 4 * nparts + 16 * npts])
        out.append([[[pts[2 * j], pts[2 * j + 1]] for j in range(parts[k], parts[k + 1])] for k in range(nparts)])
    return out


def simplify(ring, tol):
    """Douglas–Peucker, kroužek zůstane uzavřený."""
    if len(ring) <= 5:
        return ring
    keep = [False] * len(ring); keep[0] = keep[-1] = True
    stack = [(0, len(ring) - 1)]
    while stack:
        a, b = stack.pop()
        ax, ay = ring[a]; bx, by = ring[b]
        dx, dy = bx - ax, by - ay; L = math.hypot(dx, dy) or 1e-9
        best, bi = -1, -1
        for i in range(a + 1, b):
            d = abs(dy * (ring[i][0] - ax) - dx * (ring[i][1] - ay)) / L
            if d > best:
                best, bi = d, i
        if best > tol:
            keep[bi] = True
            stack += [(a, bi), (bi, b)]
    r = [p for p, k in zip(ring, keep) if k]
    return r if len(r) >= 4 else ring


def main():
    kod, url = int(sys.argv[1]), sys.argv[2]
    z = zipfile.ZipFile(io.BufferedReader(RangeFile(url), buffer_size=1 << 20))
    names = {os.path.basename(i.filename).lower(): i for i in z.infolist()}
    get = lambda ext: z.read(names['plochyrzv_p.' + ext])
    enc = get('cpg').decode('ascii', 'ignore').strip() if 'plochyrzv_p.cpg' in names else 'cp1250'
    enc = 'utf-8' if enc.upper().replace('-', '') == 'UTF8' else enc
    fields, rows = read_dbf(get('dbf'), enc)
    if '--pole' in sys.argv:
        print(fields)
        for r in rows[:5]:
            print(r)
        return
    geoms = read_shp(get('shp'))
    feats = []
    for g, r in zip(geoms, rows):
        if not g or not r:
            continue
        rings = []
        for ring in g:
            xs, ys = T.transform([p[0] for p in ring], [p[1] for p in ring])
            rr = simplify([[round(x, 1), round(y, 1)] for x, y in zip(xs, ys)], 0.25)
            if len(rr) >= 4:
                rings.append(rr)
        if not rings:
            continue
        rl = {k.lower(): v for k, v in r.items()}       # pole Typ, CasH, Ident (velikost písmen se v balíčcích liší)
        feats.append({'t': (rl.get('typ') or '').strip() or None, 'c': rl.get('cash'), 'i': rl.get('ident'), 'g': rings})
    out = {'obec': kod, 'zdroj': url, 'pocet': len(feats), 'f': feats}
    os.makedirs(os.path.join(ROOT, 'data', 'js'), exist_ok=True)
    fn = os.path.join(ROOT, 'data', 'js', f'{kod}.json')
    json.dump(out, open(fn, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print(f'{kod}: {len(feats)} ploch, {os.path.getsize(fn) / 1048576:.1f} MB -> {fn}')


if __name__ == '__main__':
    main()
