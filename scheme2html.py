#!/usr/bin/env python3
"""scheme2html: turn a Kaleidoscope colour scheme into a web page.

    python3 scheme2html.py Titanium.sit            -> Titanium/index.html
    python3 scheme2html.py Titanium.sit -o out --open

The page is HTML, CSS and PNG images only (no JavaScript). It shows every
part a Kaleidoscope 2.x scheme can theme: all window kinds, active and
inactive, with their widgets, grow boxes, collapsed and pressed states;
the menu bar and pull-down menus (with every highlight colour); push,
bevel and popup buttons; checkboxes and radio buttons; scroll bars of
every size; sliders in every direction; progress bars (barber pole too);
little arrows; disclosure triangles; tabs; placards; Finder list headers
and list colours; dialog and alert backgrounds and icons; the desktop
pattern; the scheme's icons, pictures, about box and colour tables. Most
of it works: menus open, buttons press, checkboxes tick, tabs switch,
sliders slide, the window you click becomes the active one.

Reads StuffIt archives (.sit, classic and 5.x), BinHex (.hqx), MacBinary,
AppleDouble (._ files), a bare resource fork, or a scheme file on a Mac
(its resource fork is read directly). Needs only Python 3, no packages.
"""
import base64, json, os, re, struct, sys, zlib, html, hashlib, argparse

# ---------------------------------------------------------------------------
#  StuffIt
# ---------------------------------------------------------------------------

_ARSRAND = json.loads(zlib.decompress(base64.b64decode(
    "eNpVk9sRYzEIQ1tJAfkw+F3LzvbfxnIEzsx+xHODBQgh//F+vp+zvh8f8WF3xjE3x41jj+9nDD56IFpc9vUAiyS+HMAhcVkcvcVhxHuvOrpszkF6J8Go6GC7JwObrT6yDngBTkC5U7bSqA6rYhDMF+y7EQjQ2g914NdeU7VvGk+Vxqwbh6oOSQGM1OzvXpzcJ1CUoWbiesS2pldTQnbhIep0df6isy7sekk4oiRTqiB6GGwlJxy9Ec+/9IG2z+po98lvl0G0rYjPlMgaQ3FrGiM6LZRLAjfv5qihxfre/6h6RUQOGaZWxGYmKqCgDSWjzJBG/c0oyTETDLXJfXM+lmal+Ho6y2NMZEh6INFa0V3jTdGkaEs/SeiJYIxBK/Yel+vtyE19SZqeaqeFLd2TltEsYMi1sQudW/aykrRPsUV9/qTqxUshRMf+wI/coFWTItPJkS4h1iM66hAqolLOyxnqFr99nhPQ+ZwyZVlx5jziTtvfG9Kr3VVP0jobI591HLFbmW3PQdoksHzz9Jr8+ymDDrmrXc9Nz31oayvz3ps+7004LDEWlU0Ou1YKZRPWovpDkvz9B0at0vA=")))
_SIT13 = json.loads(zlib.decompress(base64.b64decode(
    "eNrFWsmO3TYQ/JXBnOcgUtw6v2LMIUDGgIEsh+QQxPC/W6RIqVdK4+dBgKdHieK+FKur9fX585d/3357/uXp67Pb/j99Ci9P8eUpvzyV9gP0y+ievWI/t+C7/nRGRiu1/OV7FcpfQTfFLrzQWjLtJZDGo77gfpSWJ6LKMq07jiGtmeOIKhejBqJefj32+uq6Lv3BCiaV/ISSP7Dr86F436yck70tiTTWSrE21QcPEN+MNE4GMp/YI4mVFV9fnjrIpPbbt9xxs98XBEHHBk5oYxe61fvOOrZywi965RgIsihqf5s01OiZycNZIG5h3+Nnnx2F0p4xo7roAip7HjiDRbSx4I6hIWdpegFKR+oblIkOEZDaHZ3qkdHv0Z5FG6mtkC+Vgma/JXK0Gn+06bh6tHhWqiHV66W3aC/7esQ7JR2Pt5rhjZB3x+qeZ11BzXeT6ozn/cQKdBNmdIAdM5HQqUhWEmmpZz3QRgtfTrnH4cq6tfYw9GvtYexh6vf1KucFe1Aq6OyIs2q/Og6vW5pnPzjQMRoMhjL9B7r/4eZhwOjDuefIdsdEJhsVGYhNkKOI+WW4wLrWkUDnQtoahbFQjlyRwjmglXQsOBj3SQN7cRwVa2DfR5TcxSmogBTMs7EdoYUzTFl0IMV7XNtsXmn3RdvdBeJwBNOGzNloJPI7eUq4+bFwTnhu+5KRBLkDRFs9ww6MJxr2jHiMKWvHEYwxkb2LDH943GrkH1iF8Sr2NtRwOZEqCXDOApeyGJpikKQsWE659z8vmdIhoJmyyJcxDZpUp1lgjuNCEXBWJFgorKggy29OdTl5EvWzSLaUlY0kOyLTctijKcGqSinM3SNooi96a5UibpgJs/7prb94V7S1oC3FglhlaL9o7Cp1xcLFKeEY7DiD1lgUyBu0x7MwoCsymAqI7uxdqcgCJ4js/ZZ0JyDSszbSkyjoHKs/2FaXgIC5kcvJ/pV1CUbN+gGs5ZUApLQd7sGQTeUkxnGDTwOiRUDrVT354v1jUg08KAX9fLlJkL53lgEPtQZ+dKjg5mTIdRc0Rvxh4k82HxnbSMfLzO6yIPUZ4ccpcKQrZpMMsypbR7WGPoeVQU8CRV42tz2YGMSOeCn8gKQcKmUBC4fIYSKPZxBNZme2Y70te1FqlSMfsyK6/edEwaeWZeoZ9Jw21A6wDR+VOYzEaKI9jeUlrXO5BcRjuanRLMdwmgqTp1THUJaApl4mNiCtE8hTmfK7oi7yPNhARHqzamFlVfUhc0yFC82w4ixGC3k6fh9Y2qAwos5+XN8TB9okRP0sClSVisaCQmNBXoxHNkwZ1btEjy6L0iSLhCjOsGLTBNtFAIZZiH1eJ4pllZNogEjXGQi4TnQFnU3BUE6OD435OC6HZYmRTtEljPd3JOkL9WciHsENDWkm7c7SMWLt7gsplnp0R3Bebsg/hjJ2pR4pYydt0DIFJrgQpTwTob2CSRbuDJHGI2xJLD8XnDvuHPdc2MFi0ILKX3v6kX/Z7wN3j6lOMkBbjY1PEn5oSXGY/iN4jm5FF6EHT1COaSxMiZoaeUXVXYA7x9CqKdLBBxqFUSlU4dy86NsJ+PID3Rmz6LKAQmicjh7e1JIM0RYMIWKZCkLAu6bBT2ZFOkUC5i6bRXEHLTccXFeYrHi6YK65gwRDG7yI9hwGRcIwlMSyzhoPt5x7mnuMXyvr56ogGFpr6z5DqzIDjonVnonRe8dq0Dzy6wDdLY0XPGnXiWJjSPnGNzegQQXc/LAAqCuffbBzAKD00EmHVdYicfuySJNFXlxjueoY+7aIKYxJa3wcgBzRoyTf00H8MV/Yw5KKTlk/4FObO82Aq29adDnyf/2EymxgFCd8fucHcHDXWPjgL6giJxMVbsrkE4J+nyjcx4mCzu3F1VDSu5MtHGcbCEshIYBPiHQVzaIq1LRWrIWMtr2S+tRciM2UEVIA+RxGO0T7ayzEJXRYJda3hAW9RPEmCw9LP2ECYsKBnSTDnRkU5ssv7sPgTDr0cDxj1+yoPyP2rCkD3nDT8vI5w09K/AgzyhfRM3fxrqishOqMzDJYmZs5sX5nZE3gdvPxwn3MLD4Zc8T7wsvDLmp8eSSZqI60ctNz4gxy5Iwtzf30wTDngiEdBfaMJyEyU6yDQu3QqSDl4UpbGzk6+NFGi75tvOiPt39+rdTIBai7rm74Wg1s6RoX3P5CzdmJod8S+KGk1i+Stri4hb5Srxax1Ki1tImoRZVa7gqptFLb0MU2SK2qurlr2rC0Upallh9brXmfM9favH9SUT+Fai3+/e3P1mgnPnBKiPxGgRHaJx1eobQKSEc0fGEnns9/ff7895f/3kZTjolqxbx++w7eBgfo")))


class _BitsBE:
    def __init__(s, d): s.d = d; s.p = 0
    def bit(s):
        i = s.p >> 3
        b = (s.d[i] >> (7 - (s.p & 7))) & 1 if i < len(s.d) else 0
        s.p += 1
        return b
    def bits(s, n):
        v = 0
        for _ in range(n): v = (v << 1) | s.bit()
        return v


_NB = 26; _ONE = 1 << (_NB - 1); _HALF = 1 << (_NB - 2)


class _Model:
    def __init__(s, first, last, inc, lim):
        s.first = first; s.n = last - first + 1; s.inc = inc; s.lim = lim; s.reset()
    def reset(s):
        s.f = [s.inc] * s.n; s.tot = s.inc * s.n


class _Arith:
    def __init__(s, b): s.b = b; s.range = _ONE; s.code = b.bits(_NB)
    def sym(s, m):
        r = s.range // m.tot
        freq = s.code // r
        cum = 0; n = 0
        while n < m.n - 1:
            if cum + m.f[n] > freq: break
            cum += m.f[n]; n += 1
        low = r * cum
        s.code -= low
        if n == m.n - 1: s.range -= low
        else: s.range = m.f[n] * r
        while s.range <= _HALF:
            s.range <<= 1; s.code = (s.code << 1) | s.b.bit()
        m.f[n] += m.inc; m.tot += m.inc
        if m.tot > m.lim:
            m.tot = 0
            for i in range(m.n):
                m.f[i] = (m.f[i] + 1) >> 1; m.tot += m.f[i]
        return m.first + n
    def bitstr(s, m, k):
        v = 0
        for i in range(k):
            if s.sym(m): v |= 1 << i
        return v


def sit_arsenic(data, outlen):
    """StuffIt method 15 (arithmetic coding + BWT + MTF)"""
    d = _Arith(_BitsBE(data))
    init = _Model(0, 1, 1, 256); sel = _Model(0, 10, 8, 1024)
    mtfm = [_Model(2, 3, 8, 1024), _Model(4, 7, 4, 1024), _Model(8, 15, 4, 1024),
            _Model(16, 31, 4, 1024), _Model(32, 63, 2, 1024), _Model(64, 127, 2, 1024),
            _Model(128, 255, 1, 1024)]
    if d.bitstr(init, 8) != ord('A') or d.bitstr(init, 8) != ord('s'):
        raise ValueError('not Arsenic data')
    bb = d.bitstr(init, 4) + 9
    out = bytearray()
    rand = _ARSRAND
    while True:
        sel.reset()
        for m in mtfm: m.reset()
        if d.sym(init): break
        rnd = d.sym(init)
        ti = d.bitstr(init, bb)
        mtf = list(range(256)); blk = bytearray()
        while True:
            s = d.sym(sel)
            if s < 2:
                zs = 1; zc = 0
                while s < 2:
                    zc += zs if s == 0 else 2 * zs
                    zs *= 2; s = d.sym(sel)
                blk += bytes([mtf[0]]) * zc
            if s == 10: break
            sym = 1 if s == 2 else d.sym(mtfm[s - 3])
            v = mtf.pop(sym); mtf.insert(0, v); blk.append(v)
        n = len(blk)
        cnt = [0] * 256
        for c in blk: cnt[c] += 1
        cum = [0] * 256; t = 0
        for i in range(256): cum[i] = t; t += cnt[i]; cnt[i] = 0
        tr = [0] * n
        for i, c in enumerate(blk): tr[cum[c] + cnt[c]] = i; cnt[c] += 1
        last = -1; count = 0; ri = 0; rc = rand[0]
        for bc in range(n):
            ti = tr[ti]; b = blk[ti]
            if rnd and rc == bc:
                b ^= 1; ri = (ri + 1) & 255; rc += rand[ri]
            if count == 4:
                count = 0
                out += bytes([last]) * b
                continue
            if b == last: count += 1
            else: count = 1; last = b
            out.append(b)
        if outlen and len(out) >= outlen: break
    return bytes(out[:outlen]) if outlen else bytes(out)


class _BitsLE:
    def __init__(s, d, p=0): s.d = d; s.p = p * 8
    def bit(s):
        i = s.p >> 3
        b = (s.d[i] >> (s.p & 7)) & 1 if i < len(s.d) else 0
        s.p += 1
        return b
    def bits(s, n):
        v = 0
        for i in range(n): v |= s.bit() << i
        return v


class _Canon:
    def __init__(s, lengths):
        s.count = [0] * 33; s.syms = []
        for L in range(1, 33):
            for i, l in enumerate(lengths):
                if l == L: s.syms.append(i); s.count[L] += 1
    def dec(s, b):
        code = first = idx = 0
        for L in range(1, 33):
            code |= b.bit(); c = s.count[L]
            if code - first < c: return s.syms[idx + code - first]
            idx += c; first = (first + c) << 1; code <<= 1
        raise ValueError('bad Huffman code')


def _s13_meta(b):
    v = 0
    for n in range(1, 13):
        v |= b.bit() << (n - 1)
        for i in range(37):
            if _SIT13['metalen'][i] == n and _SIT13['meta'][i] == v: return i
    raise ValueError('bad meta code')


def _s13_lengths(b, num):
    L = [0] * (num + 80); length = 0; i = 0
    while i < num:
        v = _s13_meta(b)
        if v == 31: length = -1
        elif v == 32: length += 1
        elif v == 33: length -= 1
        elif v == 34:
            if b.bit(): L[i] = length; i += 1
        elif v == 35:
            for _ in range(b.bits(3) + 2): L[i] = length; i += 1
        elif v == 36:
            for _ in range(b.bits(6) + 10): L[i] = length; i += 1
        else: length = v + 1
        L[i] = length; i += 1
    return L[:num]


def sit_13(d, outlen):
    """StuffIt method 13 (LZ77 + Huffman)"""
    m = d[0]; b = _BitsLE(d, 1); mode = m >> 4
    if mode == 0:
        f = _Canon(_s13_lengths(b, 321))
        s = f if m & 8 else _Canon(_s13_lengths(b, 321))
        o = _Canon(_s13_lengths(b, (m & 7) + 10))
    elif mode < 6:
        a, c, e = _SIT13['fixed'][str(mode)]
        f, s, o = _Canon(a), _Canon(c), _Canon(e)
    else:
        raise ValueError('bad method 13 mode')
    out = bytearray(); cur = f
    while len(out) < outlen:
        v = cur.dec(b)
        if v < 256: out.append(v); cur = f; continue
        cur = s
        if v < 0x13e: ln = v - 0x100 + 3
        elif v == 0x13e: ln = b.bits(10) + 65
        elif v == 0x13f: ln = b.bits(15) + 65
        else: break
        bl = o.dec(b)
        off = 1 if bl == 0 else 2 if bl == 1 else (1 << (bl - 1)) + b.bits(bl - 1) + 1
        for _ in range(ln): out.append(out[-off] if off <= len(out) else 0)
    return bytes(out[:outlen])


def sit_unpack(method, data, outlen):
    method &= 15
    if outlen == 0: return b''
    if method == 0: return bytes(data[:outlen])
    if method == 13: return sit_13(data, outlen)
    if method == 15: return sit_arsenic(data, outlen)
    raise ValueError('StuffIt method %d is not supported (expand the archive '
                     'with StuffIt Expander, then run this on the scheme file)' % method)


def sit_classic(d):
    """yield (name, type, creator, data fork, resource fork)"""
    p = 22
    while p + 112 <= len(d):
        h = d[p:p + 112]
        rm, dm, nl = h[0], h[1], h[2]
        if rm in (32, 33) or dm in (32, 33) or rm & 0xF0 == 0x20 or dm & 0xF0 == 0x20:
            p += 112; continue
        name = h[3:3 + min(nl, 63)].decode('mac_roman', 'replace')
        typ, cre = h[66:70], h[70:74]
        rl, dl, rc, dc = struct.unpack('>IIII', h[84:100])
        rdat = d[p + 112:p + 112 + rc]; ddat = d[p + 112 + rc:p + 112 + rc + dc]
        p += 112 + rc + dc
        if rm & 0x10 or dm & 0x10:
            raise ValueError('%s: the archive is encrypted' % name)
        yield name, typ, cre, (lambda dm=dm, ddat=ddat, dl=dl: sit_unpack(dm, ddat, dl)), \
            (lambda rm=rm, rdat=rdat, rl=rl: sit_unpack(rm, rdat, rl))


def sit5(d):
    """StuffIt 5 archives: yield (name, type, creator, data fork, resource fork)"""
    p = 0
    while True:
        p = d.find(b'\xa5\xa5\xa5\xa5', p)
        if p < 0: return
        e = p; p += 4
        try:
            ver = d[e + 4]; hs = struct.unpack('>H', d[e + 6:e + 8])[0]; fl = d[e + 9]
            if fl & 0x40: continue                       # folder
            if fl & 0x20: raise ValueError('the archive is encrypted')
            nl = struct.unpack('>H', d[e + 30:e + 32])[0]
            dl, dc = struct.unpack('>II', d[e + 34:e + 42]); dm = d[e + 46]
            name = d[e + 48:e + 48 + nl].decode('mac_roman', 'replace')
            q = e + hs; f2 = struct.unpack('>H', d[q:q + 2])[0]
            typ = d[q + 4:q + 8]; cre = d[q + 8:q + 12]
            q += 14 + (22 if ver == 1 else 18)
            rl = rc = rm = 0; rdat = b''
            if f2 & 1:
                rl, rc = struct.unpack('>II', d[q:q + 8]); rm = d[q + 12]; pl = d[q + 13]
                q += 14 + pl
                rdat = d[q:q + rc]; q += rc
            else:
                pl = d[q + 13] if dm != 0 else 0
            ddat = d[q:q + dc]
        except (struct.error, IndexError):
            continue
        yield name, typ, cre, (lambda dm=dm, ddat=ddat, dl=dl: sit_unpack(dm, ddat, dl)), \
            (lambda rm=rm, rdat=rdat, rl=rl: sit_unpack(rm, rdat, rl))


# ---------------------------------------------------------------------------
#  BinHex, MacBinary, AppleDouble
# ---------------------------------------------------------------------------

_HQX = '!"#$%&\'()*+,-012345689@ABCDEFGHIJKLMNPQRSTUVXYZ[`abcdefhijklmpqr'


def binhex(text):
    i = text.find(b'(This file must be converted with BinHex')
    i = text.find(b':', i if i >= 0 else 0)
    j = text.find(b':', i + 1)
    body = bytes(c for c in text[i + 1:j] if c > 32)
    bits = 0; n = 0; raw = bytearray()
    for c in body:
        v = _HQX.find(chr(c))
        if v < 0: raise ValueError('bad BinHex text')
        bits = (bits << 6) | v; n += 6
        if n >= 8:
            n -= 8; raw.append((bits >> n) & 0xFF)
    out = bytearray(); k = 0; last = 0
    while k < len(raw):                                  # 0x90 run-length
        c = raw[k]; k += 1
        if c == 0x90 and k < len(raw):
            r = raw[k]; k += 1
            if r == 0: out.append(0x90); last = 0x90
            else: out += bytes([last]) * (r - 1)
        else:
            out.append(c); last = c
    nl = out[0]; name = out[1:1 + nl].decode('mac_roman', 'replace')
    q = 1 + nl + 1
    typ, cre = out[q:q + 4], out[q + 4:q + 8]
    dl, rl = struct.unpack('>II', out[q + 10:q + 18])
    q += 20
    data = bytes(out[q:q + dl]); q += dl + 2
    return name, typ, cre, data, bytes(out[q:q + rl])


def macbinary(d):
    if len(d) < 128 or d[0] != 0 or not 1 <= d[1] <= 63 or d[74] != 0: return None
    dl, rl = struct.unpack('>II', d[83:91])
    if 128 + dl > len(d) + 512 or rl > len(d): return None
    name = d[2:2 + d[1]].decode('mac_roman', 'replace')
    sh = struct.unpack('>H', d[120:122])[0] if d[122] >= 0x81 else 0
    q = 128 + ((sh + 127) & ~127)
    data = d[q:q + dl]; q += (dl + 127) & ~127
    return name, d[65:69], d[69:73], data, d[q:q + rl]


def appledouble(d):
    if d[:4] not in (b'\x00\x05\x16\x07', b'\x00\x05\x16\x00'): return None
    n = struct.unpack('>H', d[24:26])[0]; rsrc = b''; typ = cre = b'????'
    for i in range(n):
        eid, off, ln = struct.unpack('>III', d[26 + 12 * i:38 + 12 * i])
        if eid == 2: rsrc = d[off:off + ln]
        if eid == 9: typ, cre = d[off:off + 4], d[off + 4:off + 8]
    return typ, cre, rsrc


def is_rsrc(d):
    if len(d) < 256: return False
    do, mo, dl, ml = struct.unpack('>IIII', d[:16])
    return do >= 16 and mo >= 16 and do + dl <= len(d) and mo + ml <= len(d) and ml >= 28


def find_schemes(path):
    """-> list of (name, resource fork bytes)"""
    d = open(path, 'rb').read()
    base = os.path.splitext(os.path.basename(path))[0]
    found = []

    def take(name, typ, cre, rsrc_fn, data_fn=None, depth=0):
        try:
            r = rsrc_fn()
        except Exception as e:
            print('  skipped %s: %s' % (name, e), file=sys.stderr); return
        if r and is_rsrc(r):
            try:
                res = parse_rsrc(r)
            except Exception:
                res = {}
            if typ == b'Colr' or ('cicn', -14336) in res or ('cicn', -10239) in res \
                    or ('wnd#', -14336) in res or ('cicn', -12288) in res:
                found.append((name, r)); return
        if data_fn and depth < 3:                         # an archive inside
            try:
                dd = data_fn()
            except Exception:
                return
            for x in container(dd, name, depth + 1): pass

    def container(dd, name, depth=0):
        if dd[:4] == b'SIT!' or dd[10:14] == b'rLau':
            for e in sit_classic(dd): take(*e[:3], e[4], e[3], depth)
        elif dd[:16].startswith(b'StuffIt (c)'):
            for e in sit5(dd): take(*e[:3], e[4], e[3], depth)
        elif b'(This file must be converted with BinHex' in dd[:4096]:
            n, t, c, data, rsrc = binhex(dd)
            take(n, t, c, lambda: rsrc, lambda: data, depth)
        elif appledouble(dd):
            t, c, rsrc = appledouble(dd)
            take(name.lstrip('._'), t, c, lambda: rsrc)
        elif macbinary(dd):
            n, t, c, data, rsrc = macbinary(dd)
            take(n, t, c, lambda: rsrc, lambda: data, depth)
        elif is_rsrc(dd):
            take(name, b'Colr', b'', lambda: dd)
        return []

    container(d, base)
    if not found:                                         # a scheme file on a Mac
        for fork in (path + '/..namedfork/rsrc',
                     os.path.join(os.path.dirname(path), '._' + os.path.basename(path))):
            try:
                rd = open(fork, 'rb').read()
            except OSError:
                continue
            ad = appledouble(rd)
            if ad: rd = ad[2]
            if rd: take(base, b'Colr', b'', lambda rd=rd: rd)
            if found: break
    return found


def parse_rsrc(d):
    """-> {(type, id): (name, data)}"""
    do, mo, dl, ml = struct.unpack('>IIII', d[:16]); m = d[mo:mo + ml]
    tlo, nlo = struct.unpack('>HH', m[24:28]); nt = struct.unpack('>h', m[tlo:tlo + 2])[0] + 1
    out = {}
    for i in range(nt):
        t, n, ro = struct.unpack('>4sHH', m[tlo + 2 + 8 * i:tlo + 10 + 8 * i])
        for j in range(n + 1):
            e = tlo + ro + 12 * j
            rid, no, a = struct.unpack('>hhI', m[e:e + 8]); off = a & 0xFFFFFF
            name = None
            if no != -1 and nlo + no < len(m):
                L = m[nlo + no]; name = m[nlo + no + 1:nlo + no + 1 + L].decode('mac_roman', 'replace')
            if do + off + 4 > len(d): continue
            ln = struct.unpack('>I', d[do + off:do + off + 4])[0]
            out[(t.decode('mac_roman'), rid)] = (name, d[do + off + 4:do + off + 4 + ln])
    return out

# ---------------------------------------------------------------------------
#  Pictures: cicn, ppat, PICT, icons
# ---------------------------------------------------------------------------

class Img:
    def __init__(s, w, h, px=None):
        s.w = w; s.h = h; s.px = px if px is not None else bytearray(w * h * 4)
    def get(s, x, y):
        i = (y * s.w + x) * 4
        return tuple(s.px[i:i + 4])
    def put(s, x, y, c):
        i = (y * s.w + x) * 4
        s.px[i:i + 4] = bytes(c)
    def crop(s, x, y, w, h):
        x = max(0, min(x, s.w)); y = max(0, min(y, s.h))
        w = max(0, min(w, s.w - x)); h = max(0, min(h, s.h - y))
        o = Img(w, h)
        for r in range(h):
            a = ((y + r) * s.w + x) * 4
            o.px[r * w * 4:(r + 1) * w * 4] = s.px[a:a + w * 4]
        return o
    def row(s, y): return bytes(s.px[y * s.w * 4:(y + 1) * s.w * 4])
    def col(s, x): return b''.join(bytes(s.px[(y * s.w + x) * 4:(y * s.w + x) * 4 + 4]) for y in range(s.h))
    def png(s):
        raw = b''.join(b'\0' + bytes(s.px[y * s.w * 4:(y + 1) * s.w * 4]) for y in range(s.h))
        def ch(t, d):
            return struct.pack('>I', len(d)) + t + d + struct.pack('>I', zlib.crc32(t + d) & 0xffffffff)
        return (b'\x89PNG\r\n\x1a\n' + ch(b'IHDR', struct.pack('>IIBBBBB', s.w, s.h, 8, 6, 0, 0, 0))
                + ch(b'IDAT', zlib.compress(raw, 9)) + ch(b'IEND', b''))
    def opaque(s): return all(s.px[i] == 255 for i in range(3, len(s.px), 4))


def _mac_palette8():
    v = [0xFF, 0xCC, 0x99, 0x66, 0x33, 0x00]; p = []
    for r in v:
        for g in v:
            for b in v: p.append((r, g, b))
    p = p[:215]
    ramp = [0xEE, 0xDD, 0xBB, 0xAA, 0x88, 0x77, 0x55, 0x44, 0x22, 0x11]
    p += [(x, 0, 0) for x in ramp] + [(0, x, 0) for x in ramp] + [(0, 0, x) for x in ramp]
    p += [(x, x, x) for x in ramp] + [(0, 0, 0)]
    return dict(enumerate(p))


MAC8 = _mac_palette8()
MAC4 = dict(enumerate([(255, 255, 255), (252, 243, 5), (255, 100, 2), (221, 8, 6), (242, 8, 132),
                       (70, 0, 165), (0, 0, 212), (2, 171, 234), (31, 183, 20), (0, 100, 17),
                       (86, 44, 5), (144, 113, 58), (192, 192, 192), (128, 128, 128),
                       (64, 64, 64), (0, 0, 0)]))
MAC1 = {0: (255, 255, 255), 1: (0, 0, 0)}


def _ctab(d, p):
    if p + 8 > len(d): return {}, p
    seed, flags, n = struct.unpack_from('>IHh', d, p)
    cols = {}
    for i in range(max(0, n + 1)):
        if p + 16 + i * 8 > len(d): break
        v, r, g, b = struct.unpack_from('>HHHH', d, p + 8 + i * 8)
        cols[i if flags & 0x8000 else v & 0xFF] = (r >> 8, g >> 8, b >> 8)
    return cols, p + 8 + (max(0, n) + 1) * 8


def _pixmap(d, p):
    """PixMap at p (with its baseAddr field) -> dict"""
    rb, t, l, b, r = struct.unpack_from('>Hhhhh', d, p + 4)
    ptype, psize, ccount, csize = struct.unpack_from('>HHHH', d, p + 30)
    tab = struct.unpack_from('>I', d, p + 42)[0]
    return dict(rb=rb & 0x3FFF, h=b - t, w=r - l, ptype=ptype, bits=psize, cmp=ccount, tab=tab,
                pack=struct.unpack_from('>H', d, p + 16)[0])


def _row_index(row, w, bits):
    if bits == 8: return list(row[:w]) + [0] * max(0, w - len(row))
    out = []; per = 8 // bits; mask = (1 << bits) - 1
    for x in range(w):
        i = x // per
        out.append((row[i] >> (8 - bits * (x % per + 1))) & mask if i < len(row) else 0)
    return out


def _row_rgb(row, w, bits):
    out = []
    for x in range(w):
        if bits == 32:
            o = x * 4
            out.append(tuple(row[o + 1:o + 4]) if o + 4 <= len(row) else (0, 0, 0))
        elif bits == 16:
            v = struct.unpack_from('>H', row, x * 2)[0] if x * 2 + 2 <= len(row) else 0
            out.append((((v >> 10) & 31) * 255 // 31, ((v >> 5) & 31) * 255 // 31, (v & 31) * 255 // 31))
        else:
            out.append((0, 0, 0))
    return out


def _indexed(px, rb, w, h, bits, cols, mask=None, mrb=0):
    img = Img(w, h)
    for y in range(h):
        if bits >= 16:
            row = _row_rgb(px[y * rb:(y + 1) * rb], w, bits)
        else:
            row = [cols.get(i, (0, 0, 0)) for i in _row_index(px[y * rb:(y + 1) * rb], w, bits)]
        for x in range(w):
            a = 255
            if mask is not None:
                a = 255 if mrb and (mask[y * mrb + x // 8] >> (7 - x % 8)) & 1 else 0
            img.put(x, y, (*row[x], a))
    return img


def cicn(d):
    pm = _pixmap(d, 0)
    mrb = struct.unpack_from('>H', d, 54)[0]
    irb = struct.unpack_from('>H', d, 68)[0]
    h, w = pm['h'], pm['w']
    p = 82
    mask = d[p:p + mrb * h]; p += mrb * h
    p += irb * h
    cols, p = _ctab(d, p)
    px = d[p:p + pm['rb'] * h]
    return _indexed(px, pm['rb'], w, h, pm['bits'], cols, mask, mrb)


def ppat(d):
    typ, pm, pd = struct.unpack_from('>HII', d, 0)
    if typ == 0 or pm == 0 or pm >= len(d):
        bits = d[28:36]; img = Img(8, 8)
        for y in range(8):
            for x in range(8):
                img.put(x, y, (0, 0, 0, 255) if bits[y] >> (7 - x) & 1 else (255, 255, 255, 255))
        return img
    m = _pixmap(d, pm)
    cols = _ctab(d, m['tab'])[0] if m['bits'] <= 8 and m['tab'] < len(d) else {}
    if not cols and m['bits'] <= 8: cols = {1: MAC1, 2: MAC4, 4: MAC4, 8: MAC8}.get(m['bits'], MAC8)
    return _indexed(d[pd:pd + m['rb'] * m['h']], m['rb'], m['w'], m['h'], m['bits'], cols)


def bw_pattern(d):
    img = Img(8, 8)
    for y in range(8):
        for x in range(8):
            img.put(x, y, (0, 0, 0, 255) if d[y] >> (7 - x) & 1 else (255, 255, 255, 255))
    return img


def _unpackbits(d, p, n):
    out = bytearray(); end = p + n
    while p < end:
        c = d[p]; p += 1
        if c < 128:
            out += d[p:p + c + 1]; p += c + 1
        elif c > 128:
            out += bytes([d[p]]) * (257 - c); p += 1
    return bytes(out)


def pict(d):
    """bitmaps of a PICT (version 1 or 2) drawn on white -> Img, or None"""
    if len(d) < 12: return None
    top, left, bot, right = struct.unpack_from('>hhhh', d, 2)
    W, H = right - left, bot - top
    if not (0 < W <= 4000 and 0 < H <= 4000): return None
    img = Img(W, H, bytearray(b'\xff' * (W * H * 4)))
    p = 10; v2 = d[p:p + 2] == b'\x00\x11'
    drew = False

    def op():
        nonlocal p
        if v2:
            p = (p + 1) & ~1
            o = struct.unpack_from('>H', d, p)[0]; p += 2
        else:
            o = d[p]; p += 1
        return o

    def region():
        nonlocal p
        n = struct.unpack_from('>H', d, p)[0]; p += n

    while p < len(d) - 1:
        o = op()
        if o == 0xFF or o == 0xFFFF: break
        if o == 0x0011: p += 2 if v2 else 1
        elif o in (0x0000, 0x001C, 0x001E, 0x0038, 0x0039, 0x003A, 0x003B, 0x003C,
                   0x0048, 0x0049, 0x004A, 0x004B, 0x004C, 0x0058, 0x0059, 0x005A, 0x005B,
                   0x005C, 0x0078, 0x0079, 0x007A, 0x007B, 0x007C, 0x02FF): pass
        elif o == 0x0C00: p += 24
        elif o in (0x0001,) or 0x0080 <= o <= 0x0084: region()
        elif o in (0x0003, 0x0005, 0x0008, 0x000D, 0x0015, 0x0016, 0x0023, 0x00A0): p += 2
        elif o in (0x0004,): p += 1
        elif o in (0x0006, 0x0007, 0x000B, 0x000C, 0x000E, 0x000F, 0x0021, 0x0068, 0x0069,
                   0x006A, 0x006B, 0x006C): p += 4
        elif o in (0x001A, 0x001B, 0x001D, 0x001F, 0x0022): p += 6
        elif o in (0x0002, 0x0009, 0x000A, 0x0010, 0x0020) or 0x0030 <= o <= 0x0034 \
                or 0x0040 <= o <= 0x0044 or 0x0050 <= o <= 0x0054 or 0x0060 <= o <= 0x0064:
            p += 12 if 0x0060 <= o <= 0x0064 else 8
        elif o in (0x0028,): p += 4; p += 1 + d[p]
        elif o in (0x0029, 0x002A): p += 1; p += 1 + d[p]
        elif o == 0x002B: p += 2; p += 1 + d[p]
        elif o == 0x002C or o == 0x002E: n = struct.unpack_from('>H', d, p)[0]; p += 2 + n
        elif 0x0070 <= o <= 0x0074: region()
        elif o == 0x00A1: p += 2; n = struct.unpack_from('>H', d, p)[0]; p += 2 + n
        elif o in (0x0090, 0x0091, 0x0098, 0x0099, 0x009A, 0x009B):
            direct = o in (0x009A, 0x009B)
            if direct: p += 4
            rb = struct.unpack_from('>H', d, p)[0]
            pixmap = bool(rb & 0x8000); rb &= 0x3FFF
            bt, bl, bb, br = struct.unpack_from('>hhhh', d, p + 2)
            bw, bh = br - bl, bb - bt
            if pixmap:
                pm = _pixmap(d, p - 4)
                p += 2 + 8 + 36
                if not direct:
                    cols, p = _ctab(d, p)
                else:
                    cols = {}
                bits = pm['bits']; packtype = pm['pack']; ccount = pm['cmp']
            else:
                p += 10; bits = 1; cols = MAC1; packtype = 0; ccount = 1
            st, sl, sb, sr = struct.unpack_from('>hhhh', d, p)
            dt, dl_, db, dr = struct.unpack_from('>hhhh', d, p + 8)
            p += 18
            if o in (0x0091, 0x0099, 0x009B): region()
            rows = []
            for y in range(bh):
                if rb < 8 or packtype == 1:
                    rows.append(d[p:p + rb]); p += rb
                else:
                    n = d[p] if rb <= 250 else struct.unpack_from('>H', d, p)[0]
                    p += 1 if rb <= 250 else 2
                    if packtype == 3:      # 16-bit: PackBits on words
                        out = bytearray(); q = p; end = p + n
                        while q < end:
                            c = d[q]; q += 1
                            if c < 128: out += d[q:q + 2 * (c + 1)]; q += 2 * (c + 1)
                            elif c > 128: out += d[q:q + 2] * (257 - c); q += 2
                        rows.append(bytes(out))
                    else:
                        rows.append(_unpackbits(d, p, n))
                    p += n
                if direct and bits == 32 and packtype == 4:
                    r = rows[-1]; c = ccount
                    if c == 4: r = r[bw:]
                    rows[-1] = bytes(b for x in range(bw)
                                     for b in (0, r[x] if x < len(r) else 0,
                                               r[bw + x] if bw + x < len(r) else 0,
                                               r[2 * bw + x] if 2 * bw + x < len(r) else 0))
            stride = bw * 4 if direct and packtype == 4 else rb
            sub = _indexed(b''.join(r[:stride].ljust(stride, b'\0') for r in rows),
                           stride, bw, bh, bits, cols)
            dw, dh = dr - dl_, db - dt
            for y in range(max(0, dh)):
                ty = dt - top + y
                sy = st - bt + (y * (sb - st) // dh if dh else 0)
                if not 0 <= ty < H or not 0 <= sy < bh: continue
                for x in range(max(0, dw)):
                    tx = dl_ - left + x
                    sx = sl - bl + (x * (sr - sl) // dw if dw else 0)
                    if 0 <= tx < W and 0 <= sx < bw:
                        img.put(tx, ty, sub.get(sx, sy))
            drew = True
        elif o == 0x8200: n = struct.unpack_from('>I', d, p)[0]; p += 4 + n   # QuickTime
        elif 0x0100 <= o <= 0x7FFF: p += (o >> 8) * 2
        else: break
    return img if drew else None


def icon_bw(d, size):
    """ICN# / ics# (icon + mask) -> Img"""
    rb = size // 8; n = rb * size
    img = Img(size, size)
    for y in range(size):
        for x in range(size):
            on = d[y * rb + x // 8] >> (7 - x % 8) & 1
            m = d[n + y * rb + x // 8] >> (7 - x % 8) & 1 if len(d) >= 2 * n else 1
            img.put(x, y, (0, 0, 0, 255) if on else (255, 255, 255, 255 if m else 0))
    return img


def icon_indexed(d, size, bits, mask):
    rb = size * bits // 8
    pal = MAC8 if bits == 8 else MAC4
    img = Img(size, size)
    for y in range(size):
        row = _row_index(d[y * rb:(y + 1) * rb], size, bits)
        for x in range(size):
            a = 255
            if mask: a = 255 if mask.get(x, y)[3] else 0
            img.put(x, y, (*pal.get(row[x], (0, 0, 0)), a))
    return img


def _icns_rle(d, n):
    out = bytearray(); p = 0
    while len(out) < n and p < len(d):
        c = d[p]; p += 1
        if c < 128: out += d[p:p + c + 1]; p += c + 1
        else: out += bytes([d[p]]) * (c - 125); p += 1
    return bytes(out[:n]).ljust(n, b'\0')


def icns(d):
    """the biggest bitmap of an icns (PNG members are passed through) -> Img or PNG bytes"""
    p = 8; parts = {}
    while p + 8 <= len(d):
        t = d[p:p + 4].decode('latin1'); ln = struct.unpack_from('>I', d, p + 4)[0]
        if ln < 8: break
        parts[t] = d[p + 8:p + ln]; p += ln
    for t in ('ic07', 'ic08', 'ic09', 'ic10', 'ic13', 'ic14', 'icp6', 'icp5'):
        if t in parts and parts[t][:8] == b'\x89PNG\r\n\x1a\n': return parts[t]
    for t, m, s in (('it32', 't8mk', 128), ('ih32', 'h8mk', 48), ('il32', 'l8mk', 32), ('is32', 's8mk', 16)):
        if t not in parts: continue
        raw = parts[t][4:] if t == 'it32' else parts[t]
        n = s * s
        rgb = raw if len(raw) == n * 4 else _icns_rle(raw, n * 3)
        mk = parts.get(m)
        img = Img(s, s)
        for i in range(n):
            if len(raw) == n * 4: c = (rgb[i * 4 + 1], rgb[i * 4 + 2], rgb[i * 4 + 3])
            else: c = (rgb[i], rgb[n + i], rgb[2 * n + i])
            img.put(i % s, i // s, (*c, mk[i] if mk and i < len(mk) else 255))
        return img
    for t, mt, s, bits in (('icl8', 'ICN#', 32, 8), ('ics8', 'ics#', 16, 8), ('icl4', 'ICN#', 32, 4)):
        if t in parts:
            return icon_indexed(parts[t], s, bits, icon_bw(parts[mt], s) if mt in parts else None)
    if 'ICN#' in parts: return icon_bw(parts['ICN#'], 32)
    return None

def crsr(d):
    """colour cursor -> (Img 16x16, hot x, hot y)"""
    pm_off, pd_off = struct.unpack_from('>II', d, 2)
    mask = d[52:84]; hy, hx = struct.unpack_from('>hh', d, 84)
    try:
        m = _pixmap(d, pm_off)
        cols = _ctab(d, m['tab'])[0] if m['bits'] <= 8 else {}
        img = _indexed(d[pd_off:pd_off + m['rb'] * m['h']], m['rb'], m['w'], m['h'], m['bits'], cols)
    except Exception:
        img = icon_bw(d[20:52] + d[52:84], 16)
    for y in range(16):
        for x in range(16):
            if not (mask[y * 2 + x // 8] >> (7 - x % 8)) & 1:
                img.put(x, y, (0, 0, 0, 0))
    return img, max(0, min(15, hx)), max(0, min(15, hy))


def snd_wav(d):
    """'snd ' with sampled sound -> WAV bytes, or None"""
    try:
        fmt = struct.unpack_from('>H', d, 0)[0]
        if fmt == 1:
            nmod = struct.unpack_from('>H', d, 2)[0]; p = 4 + 6 * nmod
        else:
            p = 4
        ncmd = struct.unpack_from('>H', d, p)[0]; p += 2
        hdr = None
        for i in range(ncmd):
            cmd, p1, p2 = struct.unpack_from('>HHI', d, p + 8 * i)
            if cmd & 0x7FFF in (0x51, 0x50): hdr = p2
        if hdr is None: return None
        rate = struct.unpack_from('>I', d, hdr + 8)[0] >> 16
        enc = d[hdr + 20]
        if enc == 0:
            n = struct.unpack_from('>I', d, hdr + 4)[0]
            pcm = d[hdr + 22:hdr + 22 + n]; ch = 1; bits = 8
        elif enc == 0xFF:
            ch = struct.unpack_from('>I', d, hdr + 4)[0]
            frames = struct.unpack_from('>I', d, hdr + 22)[0]
            bits = struct.unpack_from('>H', d, hdr + 48)[0]
            pcm = d[hdr + 64:hdr + 64 + frames * ch * bits // 8]
            if bits == 16:
                pcm = b''.join(pcm[i + 1:i + 2] + pcm[i:i + 1] for i in range(0, len(pcm) - 1, 2))
        else:
            return None
        if not pcm or not 1000 < rate < 200000: return None
        ba = ch * bits // 8
        return (b'RIFF' + struct.pack('<I', 36 + len(pcm)) + b'WAVEfmt ' +
                struct.pack('<IHHIIHH', 16, 1, ch, rate, rate * ba, ba, bits) +
                b'data' + struct.pack('<I', len(pcm)) + pcm)
    except (struct.error, IndexError):
        return None


def be16s(d, i): return struct.unpack_from('>h', d, i)[0]


def parse_wnd(d):
    """'wnd#' -> dict(rects={part: (t, l, b, r)}, sides=[top, bottom, left, right])"""
    p = 0; n = be16s(d, p) + 1; p += 2; rects = {}
    for i in range(n):
        part, t, l, b, r = struct.unpack_from('>hhhhh', d, p); p += 10
        rects.setdefault(part, (t, l, b, r))
    sides = []
    for s in range(4):
        if p + 2 > len(d): sides.append([]); continue
        n = be16s(d, p) + 1; p += 2; lst = []
        for i in range(max(0, n)):
            if p + 4 > len(d): break
            lst.append(struct.unpack_from('>hh', d, p)); p += 4
        sides.append(lst)
    return dict(rects=rects, sides=sides)


def segs_list(lst, size, widgets=(1, 2, 3)):
    """a wnd# side list -> [(start, length, kind)]. kind 0 fixed, 1 tiled, 2 title,
    3 stretched (code 18), 4 tiled from the far end (11, 14). Entries are (code, end);
    [0, end of entry 0) and anything past the last end are fixed corners. Codes 2/3/4
    are the gaps of the close/zoom/collapse boxes, 15/16/17 the art drawn when the
    window has no such box. None if the side has no list or nothing in it grows."""
    if not lst: return None
    out = []; start = 0; grows = False
    first = min(max(lst[0][1], 0), size)
    if first > 0: out.append((0, first, 0))
    start = first
    for code, end in lst[1:]:
        end = min(end, size)
        if end <= start: continue
        w = end - start; seg = (start, w); start = end
        if code == 0 or code in (13, 14): continue
        if code in (2, 3, 4) and code - 1 not in widgets: continue
        if code in (15, 16, 17) and code - 14 in widgets: continue
        kind = 0
        if code == 5: kind = 2
        elif code in (8, 12): kind = 1
        elif code == 11: kind = 4
        elif code == 18: kind = 3
        if kind in (1, 3, 4): grows = True
        out.append((seg[0], w, kind))
    if start < size: out.append((start, size - start, 0))
    return out if grows or any(k == 2 for _, _, k in out) else None


def segs3(a, b, size):
    out = []
    if a > 0: out.append((0, a, 0))
    if b > a: out.append((a, b - a, 1))
    if size > b: out.append((b, size - b, 0))
    return out


def colour_table(d):
    """clut / wctb / dctb / actb / cctb / mctb -> [(index or part, (r, g, b))]"""
    if len(d) < 8: return []
    seed, flags, n = struct.unpack_from('>IHh', d, 0); out = []
    for i in range(max(0, n + 1)):
        if 16 + i * 8 > len(d): break
        v, r, g, b = struct.unpack_from('>HHHH', d, 8 + i * 8)
        out.append((i if flags & 0x8000 else v, (r >> 8, g >> 8, b >> 8)))
    return out


def hexc(c): return '#%02x%02x%02x' % tuple(c[:3])


def lum(c): return (c[0] * 299 + c[1] * 587 + c[2] * 114) // 1000


def esc(s): return html.escape(str(s), quote=True)


WCTB_PARTS = {0: 'content', 1: 'frame', 2: 'text', 3: 'highlight', 4: 'title bar',
              5: 'frame light', 6: 'frame dark', 7: 'title bar light', 8: 'title bar dark',
              9: 'dialog light', 10: 'dialog dark', 11: 'tinge light', 12: 'tinge dark'}
CCTB_PARTS = {0: 'frame', 1: 'body', 2: 'text', 3: 'thumb', 4: 'frame light', 5: 'frame dark'}
MCTB_NOTE = 'menu colours (id, item, title, background...)'


class Scheme:
    """resources of one scheme, decoded on demand, written into out/img"""

    def __init__(s, res, out):
        s.res = res; s.out = out; s.files = {}; s.used = set(); s.cache = {}
        os.makedirs(os.path.join(out, 'img'), exist_ok=True)

    def has(s, t, i): return (t, i) in s.res
    def data(s, t, i): return s.res[(t, i)][1] if (t, i) in s.res else None
    def name(s, t, i): return (s.res.get((t, i)) or (None, None))[0]

    def img(s, t, i):
        """decoded picture (cicn, ppat, PICT, icns...) or None; marks it used"""
        k = (t, i)
        if k in s.cache: return s.cache[k]
        d = s.data(t, i); v = None
        if d:
            try:
                if t == 'cicn': v = cicn(d)
                elif t == 'ppat': v = ppat(d)
                elif t == 'PICT': v = pict(d)
                elif t == 'icns': v = icns(d)
                elif t in ('ICN#', 'ics#'): v = icon_bw(d, 32 if t == 'ICN#' else 16)
                elif t in ('icl8', 'ics8', 'icl4', 'ics4'):
                    sz = 32 if t[2] == 'l' else 16; m = 'ICN#' if sz == 32 else 'ics#'
                    v = icon_indexed(d, sz, int(t[3]), s.img(m, i) if s.has(m, i) else None)
                elif t == 'PAT ': v = bw_pattern(d)
                elif t == 'crsr': v = crsr(d)[0]
            except Exception as e:
                print('  could not decode %s %d: %s' % (t, i, e), file=sys.stderr)
        s.cache[k] = v
        return v

    def cicn(s, i): return s.img('cicn', i)

    def cinf(s, i):
        d = s.data('cinf', i)
        if not d or len(d) < 14: return None
        return dict(corner=d[0], corner2=d[1], bg=(be16s(d, 6), be16s(d, 8)), text=(be16s(d, 10), be16s(d, 12)))

    def part(s, i):
        """cicn i with its colour samples removed -> (Img, text colour or None), or (None, None)"""
        k = ('part', i)
        if k in s.cache: return s.cache[k]
        im = s.cicn(i); tc = None
        if im:
            ci = s.cinf(i)
            if ci:
                (by, bx), (ty, tx) = ci['bg'], ci['text']
                if 0 <= ty < im.h and 0 <= tx < im.w:
                    t = im.get(tx, ty)
                    if t[3]: tc = t
                    if 0 <= by < im.h and 0 <= bx < im.w:
                        im = Img(im.w, im.h, bytearray(im.px)); im.put(tx, ty, im.get(bx, by))
            if ci:   # a sample pixel the cinf does not point at: a lone dot in a plain field
                lone = []
                for y in range(1, im.h - 1):
                    for x in range(1, im.w - 1):
                        n = {im.get(x + dx, y + dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1) if dx or dy}
                        if len(n) == 1 and im.get(x, y) not in n: lone.append((x, y, n.pop()))
                if 1 <= len(lone) <= 2:
                    im = Img(im.w, im.h, bytearray(im.px))
                    for x, y, c in lone:
                        tc = im.get(x, y)
                        im.put(x, y, c)
        s.cache[k] = (im, tc)
        return im, tc

    def url(s, im, hint='p'):
        """write the picture (Img or PNG bytes) once -> its path in the page"""
        if im is None: return None
        data = im if isinstance(im, bytes) else im.png()
        h = hashlib.sha1(data).hexdigest()[:12]
        if h not in s.files:
            fn = 'img/%s_%s.png' % (re.sub(r'[^a-z0-9]+', '', hint.lower())[:16] or 'p', h)
            with open(os.path.join(s.out, fn), 'wb') as f: f.write(data)
            s.files[h] = fn
        return s.files[h]

    def u(s, t, i):
        im = s.part(i)[0] if t == 'cicn' else s.img(t, i)
        if im is not None: s.used.add((t, i))
        return s.url(im, '%s%d' % (t, i))

    # ---- slicing -------------------------------------------------------------

    @staticmethod
    def _run(seq):
        best = (0, -1); a = 0
        for i in range(1, len(seq) + 1):
            if i == len(seq) or seq[i] != seq[a]:
                if i - a > best[1] - best[0] + 1: best = (a, i - 1)
                a = i
        return best

    def insets(s, im, i=None):
        """9-slice insets (top, right, bottom, left) that leave a stretchable middle"""
        ci = s.cinf(i) if i is not None else None
        if ci and ci['corner'] and 2 * ci['corner'] < min(im.w, im.h):
            c = ci['corner']; c2 = ci['corner2'] if ci['corner2'] and 2 * ci['corner2'] < im.w else c
            return c, c2, c, c2
        def axis(n, getter):
            a, b = s._run([getter(k) for k in range(n)])
            if b - a + 1 >= 2 and n > 2: return a, n - 1 - b
            m = (n - 1) // 2
            return m, n - 1 - m
        l, r = axis(im.w, im.col); t, b = axis(im.h, im.row)
        return t, r, b, l

    def nine(s, i, im=None):
        """CSS for a 9-slice of cicn i"""
        if im is None: im = s.part(i)[0]
        if im is None: return ''
        t, r, b, l = s.insets(im, i)
        s.used.add(('cicn', i))
        return ('border-style:solid;border-width:%dpx %dpx %dpx %dpx;'
                'border-image:url(%s) %d %d %d %d fill stretch;' % (t, r, b, l, s.url(im, 'c%d' % i), t, r, b, l))

    def hbar(s, i, im=None):
        """CSS for a bar as tall as its picture that stretches sideways (menu bar, titles)"""
        if im is None: im = s.part(i)[0]
        if im is None: return ''
        t, r, b, l = s.insets(im, i)
        s.used.add(('cicn', i))
        return ('border-style:solid;border-width:0 %dpx 0 %dpx;height:%dpx;box-sizing:border-box;'
                'border-image:url(%s) 0 %d 0 %d fill stretch;' % (r, l, im.h, s.url(im, 'c%d' % i), r, l))

    def textcol(s, i, dflt=None):
        """the text colour sampled in cicn i, made readable on the picture's middle"""
        im, tc = s.part(i)
        if im is None: return dflt
        from collections import Counter
        ops = Counter(im.get(x, y) for y in range(im.h) for x in range(im.w) if im.get(x, y)[3])
        if not ops: return hexc(tc) if tc else dflt
        bg = ops.most_common(1)[0][0]
        if tc is None or abs(lum(tc) - lum(bg)) < 90:
            return '#000000' if lum(bg) > 140 else '#ffffff'
        return hexc(tc)

    def common_strip(s, i, vertical=False):
        """the commonest column (or row) of cicn i, for tiling a divider"""
        im = s.part(i)[0]
        if im is None: return None
        from collections import Counter
        if vertical:
            c = Counter(im.row(y) for y in range(im.h)).most_common(1)[0][0]
            return s.url(Img(im.w, 1, bytearray(c)), 'c%d' % i)
        c = Counter(im.col(x) for x in range(im.w)).most_common(1)[0][0]
        s.used.add(('cicn', i))
        return s.url(Img(1, im.h, bytearray(c)), 'c%d' % i)

    def bg(s, i, kinds=('cicn', 'ppat')):
        """tiled background from a cicn or ppat with this id"""
        for k in kinds:
            if s.has(k, i):
                u = s.u(k, i)
                if u: return 'background:url(%s) repeat;' % u
        return ''

# ---------------------------------------------------------------------------
#  The page
# ---------------------------------------------------------------------------

def INACT(sel):
    """selectors for a window (written '&') that is not the active one"""
    return ', '.join(sel.replace('&', w) for w in (
        '.win.force-i',
        'body:has(.win:focus-within) .win:not(:focus-within):not(.force-a)',
        'body:not(:has(.win:focus-within)) .win:not(.front):not(.force-a)'))


# key, label, wnd#, active cicn, inactive cicn, grow box (inactive, active), pressed widgets
KINDS = [
    ('doc', 'Document window', -14336, -14335, -14336, (-14334, -14333), -14330),
    ('doccol', 'Collapsed document window', -14332, -14331, -14332, None, None),
    ('dlg', 'Dialog', -14328, -14327, -14328, None, None),
    ('alert', 'Alert', -14326, -14325, -14326, None, None),
    ('mm', 'Movable modal dialog', -14324, -14323, -14324, (-14310, -14309), None),
    ('malert', 'Movable alert', -14322, -14321, -14322, None, None),
    ('util', 'Utility window', -14304, -14303, -14304, (-14294, -14293), -14298),
    ('utilcol', 'Collapsed utility window', -14300, -14299, -14300, None, None),
    ('side', 'Side floating utility window', -14296, -14295, -14296, (-14302, -14301), -14290),
    ('sidecol', 'Collapsed side utility window', -14292, -14291, -14292, None, None),
    ('tless', 'Utility window without title', -14288, -14287, -14288, (-14286, -14285), None),
    ('tlesscol', 'Collapsed utility window without title', -14284, -14283, -14284, None, None),
    ('popup', 'Popup window', -12320, -12320, -12319, None, None),
]
OLD_KINDS = [('doc', 'Document window', -14331, -14332, -14336),
             ('dlg', 'Dialog', -14325, -14326, -14328),
             ('alert', 'Alert', -14321, -14322, -14324),
             ('util', 'Utility window', -14314, -14316, -14320)]

NAMES = {}   # id -> what it is, for the parts gallery
for _i, _n in [
        (-14336, 'document window, inactive'), (-14335, 'document window, active'),
        (-14334, 'grow box, inactive'), (-14333, 'grow box, active'),
        (-14332, 'collapsed document, inactive'), (-14331, 'collapsed document, active'),
        (-14330, 'document widgets, pressed'), (-14329, 'alternate zoom box'),
        (-14328, 'dialog, inactive'), (-14327, 'dialog, active'), (-14326, 'alert, inactive'),
        (-14325, 'alert, active'), (-14324, 'movable modal, inactive'), (-14323, 'movable modal, active'),
        (-14322, 'movable alert, inactive'), (-14321, 'movable alert, active'),
        (-14310, 'movable modal grow box, inactive'), (-14309, 'movable modal grow box, active'),
        (-14305, 'Kaleidoscope icon'), (-14304, 'utility window, inactive'), (-14303, 'utility window, active'),
        (-14302, 'large utility grow box, inactive'), (-14301, 'large utility grow box, active'),
        (-14300, 'collapsed utility, inactive'), (-14299, 'collapsed utility, active'),
        (-14298, 'utility widgets, pressed'), (-14297, 'alternate utility zoom boxes'),
        (-14296, 'side utility, inactive'), (-14295, 'side utility, active'),
        (-14294, 'utility grow box, inactive'), (-14293, 'utility grow box, active'),
        (-14292, 'collapsed side utility, inactive'), (-14291, 'collapsed side utility, active'),
        (-14290, 'side utility widgets, pressed'), (-14289, 'alternate side zoom boxes'),
        (-14288, 'titleless utility, inactive'), (-14287, 'titleless utility, active'),
        (-14286, 'small utility grow box, inactive'), (-14285, 'small utility grow box, active'),
        (-14284, 'collapsed titleless, inactive'), (-14283, 'collapsed titleless, active'),
        (-14278, 'small utility grow box, inactive'), (-14277, 'small utility grow box, active'),
        (-12320, 'popup window, active'), (-12319, 'popup window, inactive'),
        (-12318, 'popup window frame, disabled'), (-12317, 'popup window tab, disabled'),
        (-12288, 'menu bar (1.x)'), (-12240, 'menu bar'), (-12239, 'menu title'),
        (-12238, 'menu title, selected'), (-12237, 'pull-down menu'), (-12236, 'menu item, selected'),
        (-12235, 'menu divider'), (-12234, 'popup menu'), (-12233, 'popup menu item, selected'),
        (-12232, 'popup menu divider'), (-12231, 'application menu grabber'),
        (-12230, 'application menu grabber, pressed'), (-12229, 'application menu grabber, inactive'),
        (-12228, 'pull-down menu border'), (-12227, 'pull-down menu shadow'),
        (-12226, 'standalone menu border'), (-12225, 'standalone menu shadow'),
        (-10240, 'push button, inactive'), (-10239, 'push button'), (-10238, 'push button, pressed'),
        (-10232, 'default ring, inactive'), (-10231, 'default ring'), (-10230, 'default ring, pressed'),
        (-10224, 'progress track (1.x)'), (-10208, 'vertical thumb'), (-10207, 'vertical thumb, pressed'),
        (-10206, 'horizontal thumb'), (-10205, 'horizontal thumb, pressed'),
        (-10080, 'progress frame'), (-10079, 'progress fill'), (-10078, 'progress track'),
        (-10077, 'progress frame, inactive'), (-10076, 'progress fill, inactive'),
        (-10075, 'progress track, inactive'),
        (-10048, 'little arrows, inactive'), (-10047, 'little arrows'), (-10046, 'little arrows, up pressed'),
        (-10045, 'little arrows, down pressed'),
        (-9984, 'large rear tab, disabled'), (-9983, 'large rear tab'), (-9982, 'large rear tab, pressed'),
        (-9981, 'large front tab, disabled'), (-9980, 'large front tab'), (-9978, 'large tab pane, inactive'),
        (-9977, 'large tab pane'), (-9976, 'small rear tab, disabled'), (-9975, 'small rear tab'),
        (-9974, 'small rear tab, pressed'), (-9973, 'small front tab, disabled'), (-9972, 'small front tab'),
        (-9970, 'small tab pane, inactive'), (-9969, 'small tab pane'),
        (-9792, 'placard, inactive'), (-9791, 'placard'), (-9790, 'placard, pressed'),
        (-9776, 'dialog background'), (-9775, 'dialog background, inactive'),
        (-9774, 'alert background'), (-9773, 'alert background, inactive'),
        (-9568, 'list header, inactive'), (-9567, 'list header'), (-9552, 'desktop name background'),
        (-9551, 'icon view background'), (-9550, 'list background'), (-9549, 'list sort column'),
        (-9548, 'list divider'), (-9547, 'notification window'),
        (-8272, 'vertical ghost thumb'), (-8271, 'horizontal ghost thumb'),
        (-8254, 'small vertical ghost thumb'), (-8253, 'small horizontal ghost thumb'),
        (-8252, 'small vertical thumb'), (-8251, 'small vertical thumb, pressed'),
        (-8250, 'small horizontal thumb'), (-8249, 'small horizontal thumb, pressed'),
        (17, 'desktop pattern'), (42, 'utility pattern'),
        (0, 'stop alert icon'), (1, 'note alert icon'), (2, 'caution alert icon'),
        (3000, 'stop alert icon'), (3001, 'note alert icon'), (3002, 'caution alert icon')]:
    NAMES[_i] = _n
for _k, (_base, _w) in enumerate([(-10176, 'small'), (-10167, 'normal'), (-10158, 'large')]):
    for _j, _s in enumerate(['off, disabled', 'off', 'off, pressed', 'on, disabled', 'on', 'on, pressed',
                             'mixed, disabled', 'mixed', 'mixed, pressed']):
        NAMES[_base + _j] = '%s bevel button %s' % (_w, _s)
for _j, _s in enumerate(['empty', 'checked', 'mixed', 'traditional']):
    for _q, _t in enumerate(['inactive', '', 'pressed']):
        NAMES[-9504 + 3 * _j + _q] = ('checkbox %s %s' % (_s, _t)).strip()
for _j, _s in enumerate(['off', 'on', 'mixed']):
    for _q, _t in enumerate(['inactive', '', 'pressed']):
        NAMES[-9492 + 3 * _j + _q] = ('radio button %s %s' % (_s, _t)).strip()
for _base, _o in [(-8288, 'horizontal'), (-8280, 'vertical')]:
    for _j, _s in enumerate(['disabled', 'empty', 'normal', 'pressed']):
        NAMES[_base + _j] = '%s scroll bar, %s' % (_o, _s)
        NAMES[_base + 4 + _j] = '%s scroll bar with double arrows, %s' % (_o, _s)
for _base, _o in [(-8270, 'small horizontal'), (-8262, 'small vertical')]:
    for _j, _s in enumerate(['disabled', 'empty', 'normal', 'pressed']):
        NAMES[_base + _j] = '%s scroll bar, %s' % (_o, _s)
        NAMES[_base + 4 + _j] = '%s scroll bar with double arrows, %s' % (_o, _s)
SLIDERS = [  # key, label, tracks (inactive, normal, pressed), thumbs, ticks (inactive, active), vertical
    ('down', 'pointing down', (-10144, -10143, -10142), -10141, (-10140, -10139), False),
    ('up', 'pointing up', (-10138, -10137, -10136), -10135, (-10134, -10133), False),
    ('hnd', 'horizontal, no direction', (-10132, -10131, -10130), -10129, None, False),
    ('right', 'pointing right', (-10128, -10127, -10126), -10125, (-10124, -10123), True),
    ('left', 'pointing left', (-10122, -10121, -10120), -10119, (-10118, -10117), True),
    ('vnd', 'vertical, no direction', (-10116, -10115, -10114), -10113, None, True)]
for _k, _l, _t, _th, _ti, _v in SLIDERS:
    for _j, _s in enumerate(['inactive', '', 'pressed']):
        NAMES[_t[_j]] = ('slider track %s %s' % (_l, _s)).strip()
    NAMES[_th] = 'slider thumbs %s' % _l
    if _ti: NAMES[_ti[0]] = 'tick mark %s, inactive' % _l; NAMES[_ti[1]] = 'tick mark %s' % _l
for _j, _s in enumerate(['inactive', '', 'pressed']):
    NAMES[-10112 + _j] = ('disclosure triangle, right %s' % _s).strip()
    NAMES[-10104 + _j] = ('disclosure triangle, down %s' % _s).strip()
for _j in range(3):
    NAMES[-10109 + _j] = 'disclosure triangle opening, step %d' % (_j + 1)
    NAMES[-10101 + _j] = 'disclosure triangle closing, step %d' % (_j + 1)
for _j, _s in enumerate(['inactive', '', 'pressed']):
    NAMES[-8208 + _j] = ('popup button text part %s' % _s).strip()
    NAMES[-8205 + _j] = ('popup button arrow part %s' % _s).strip()
    NAMES[-8202 + _j] = ('popup button, arrow only %s' % _s).strip()
    NAMES[-8199 + _j] = ('large popup arrow %s' % _s).strip()
    NAMES[-8196 + _j] = ('small popup arrow %s' % _s).strip()
    NAMES[-8224 + _j] = ('button part (unknown) %s' % _s).strip()
    NAMES[-8216 + _j] = ('button part (unknown) %s' % _s).strip()
COLOURS = ['Lavender', 'Gold', 'Emerald', 'Turquoise', 'Crimson', 'Magenta', 'Sapphire', 'Silver']
COLOURS2 = ['Aquamarine', 'Copper', 'French Blue', 'Ivy', 'Lime', 'Nutmeg', 'Olive', 'Plum', 'Rose', 'Teal']
for _j, _c in enumerate(COLOURS):
    NAMES[-12287 + _j] = 'menu highlight: %s' % _c
    NAMES[-10223 + _j] = 'progress bar: %s' % _c
for _j, _c in enumerate(COLOURS2):
    NAMES[-12256 + _j] = 'menu highlight: %s' % _c
    for _q, _s in enumerate(['vertical', 'vertical, pressed', 'horizontal', 'horizontal, pressed']):
        NAMES[-9472 + 4 * _j + _q] = '%s thumb, %s' % (_c, _s)
for _j, _c in enumerate(['Olive', 'Plum', 'Rose', 'Teal']):
    NAMES[-10074 + _j] = 'progress bar: %s' % _c
for _j in range(32):
    NAMES.setdefault(-4000 + _j, 'popup menu icon')


class Page:
    def __init__(s, S, title):
        s.S = S; s.title = title; s.css = []; s.kinds = {}; s.uid = 0

    def add(s, *rules): s.css.extend(rules)

    def nid(s, p='x'):
        s.uid += 1
        return '%s%d' % (p, s.uid)

    # ---- windows ---------------------------------------------------------

    def kind(s, key):
        """CSS for a window kind (once) -> its description, or None"""
        if key in s.kinds: return s.kinds[key]
        S = s.S; k = None
        for kk in KINDS:
            if kk[0] == key: k = kk
        r = None
        if k and (S.has('wnd#', -14336) or not S.has('cicn', -14331)):
            r = s._kind_new(*k)
        if r is None:
            r = s._kind_old(key)
        s.kinds[key] = r
        return r

    def _kind_new(s, key, label, wid, ac, ic, grow, pressed):
        S = s.S
        A = S.cicn(ac); I = S.cicn(ic) if ic != ac else None
        if A is None: A, I = I, None
        if A is None: return None
        if I is None or (I.w, I.h) != (A.w, A.h): I = A
        S.used.update({('cicn', ac), ('cicn', ic)})
        W, H = A.w, A.h
        lay = None
        if S.has('wnd#', wid):
            try: lay = parse_wnd(S.data('wnd#', wid))
            except Exception: lay = None
        ct = lay['rects'].get(0) if lay else None
        if not ct or not (0 <= ct[0] < ct[2] <= H and 0 <= ct[1] < ct[3] <= W):
            t, r, b, l = S.insets(A)
            ct = (t, l, H - b, W - r); lay = None
        ct_t, ct_l, ct_b, ct_r = ct
        sides = lay['sides'] if lay else [[], [], [], []]
        C = '.k-' + key
        css = []

        widgets = tuple(p for p in (1, 2, 3) if lay and p in lay['rects'])

        def cell(name, x, y, w, h, kd, vert):
            """one piece of the frame; kd 0 fixed, 1 tiled, 3 stretched, 4 tiled from the far end"""
            if w <= 0 or h <= 0: return
            grows = kd in (1, 3, 4)
            ua = S.url(A.crop(x, y, w, h), key); ui = S.url(I.crop(x, y, w, h), key)
            if not grows:
                size = 'flex:0 0 %dpx;' % (h if vert else w); rep = 'no-repeat'
            else:
                size = 'flex:1 1 0;%s:0;' % ('min-height' if vert else 'min-width')
                rep = ('repeat-y' if vert else 'repeat-x')
                if kd == 3: rep = 'no-repeat;background-size:100% 100%'
                if kd == 4: rep += ';background-position:right bottom'
            css.append('%s .%s{%sbackground:url(%s) %s}' % (C, name, size, ua, rep))
            if ui != ua: css.append('%s{background-image:url(%s)}' % (INACT('&%s .%s' % (C, name)), ui))

        def band(name, y, h, lst):
            if h <= 0: return ''
            sg = segs_list(lst, W, widgets) or segs3(ct_l, ct_r, W)
            out = []; has_title = False
            for j, (x, w, kd) in enumerate(sg):
                cn = '%s%d' % (name, j)
                if kd == 2:
                    ua = S.url(A.crop(x, y, w, h), key); ui = S.url(I.crop(x, y, w, h), key)
                    css.append('%s .%s{flex:0 1 auto;min-width:%dpx;background:url(%s) repeat-x}' % (C, cn, w, ua))
                    if ui != ua: css.append('%s{background-image:url(%s)}' % (INACT('&%s .%s' % (C, cn)), ui))
                    out.append('<b class="%s tslot"><span class="tt">@TITLE@</span></b>' % cn); has_title = True
                else:
                    cell(cn, x, y, w, h, kd, False)
                    out.append('<b class="%s"></b>' % cn)
                if kd in (0, 2): s_fixed[name] = s_fixed.get(name, 0) + w
            css.append('%s .%s{display:flex;height:%dpx;flex:0 0 %dpx}' % (C, name, h, h))
            return '<div class="%s">%s</div>' % (name, ''.join(out)), has_title

        s_fixed = {}
        top = band('wt', 0, ct_t, sides[0] if sides else [])
        bot = band('wb', ct_b, H - ct_b, sides[1] if len(sides) > 1 else [])

        def column(name, x, w, lst):
            if w <= 0: return ''
            sg = segs_list(lst, H, widgets) or segs3(ct_t, ct_b, H)
            rows = []
            for (y, h, kd) in sg:
                a = max(y, ct_t); b = min(y + h, ct_b)
                if b > a: rows.append((a, b - a, kd))
            if not any(kd in (1, 3, 4) for _, _, kd in rows):
                rows = [(ct_t, ct_b - ct_t, 1)] if not rows else rows[:-1] + [(rows[-1][0], rows[-1][1], 1)]
            out = []
            for j, (y, h, kd) in enumerate(rows):
                cn = '%s%d' % (name, j)
                cell(cn, x, y, w, h, kd if kd != 2 else 0, True)
                out.append('<b class="%s"></b>' % cn)
            css.append('%s .%s{display:flex;flex-direction:column;flex:0 0 %dpx}' % (C, name, w))
            return '<div class="%s">%s</div>' % (name, ''.join(out))

        left = column('wl', 0, ct_l, sides[2] if len(sides) > 2 else [])
        right = column('wr', ct_r, W - ct_r, (sides[3] if len(sides) > 3 and sides[3] else sides[2]) if len(sides) > 2 else [])
        # content colour: from the picture, else the colour tables, else white
        cx, cy = (ct_l + ct_r) // 2, (ct_t + ct_b) // 2
        pc = A.get(cx, cy) if 0 <= cx < W and 0 <= cy < H else (255, 255, 255, 0)
        content = hexc(pc) if pc[3] else '#fff'
        css.append('%s .wc{background:%s}' % (C, content))
        # title text colour: readable on the title slot
        trect = lay['rects'].get(4) if lay else None
        ty = (trect[0] + trect[2]) // 2 if trect else ct_t // 2
        tx = (trect[1] + trect[3]) // 2 if trect else W // 2
        tcol = A.get(min(tx, W - 1), min(max(ty, 0), H - 1)) if W and H else (255, 255, 255, 255)
        tcol_i = I.get(min(tx, W - 1), min(max(ty, 0), H - 1)) if W and H else tcol
        css.append('%s .tt{color:%s;line-height:%dpx}' % (C, '#000' if lum(tcol) > 110 else '#fff', max(ct_t, 12)))
        css.append('%s{color:%s}' % (INACT('&%s .tt' % C), '#777' if lum(tcol_i) > 110 else '#bbb'))
        if trect and top and not top[1]:
            css.append('%s .tover{top:%dpx;height:%dpx;line-height:%dpx}' % (
                C, trect[0], max(1, trect[2] - trect[0]), max(1, trect[2] - trect[0])))
        # widgets
        wg = []
        P = S.cicn(pressed) if pressed else None
        if P: S.used.add(('cicn', pressed))
        for part in (1, 2, 3, 6, 7):
            rc = lay['rects'].get(part) if lay else None
            if not rc: continue
            t, l, b, r = rc
            if not (0 <= t < b <= H and 0 <= l < r <= W): continue
            pos = 'left:%dpx' % l if l < W // 2 else 'right:%dpx' % (W - r)
            css.append('%s .wg%d{top:%dpx;%s;width:%dpx;height:%dpx}' % (C, part, t, pos, r - l, b - t))
            if P and part in (1, 2, 3):
                ws = [(lay['rects'][q][3] - lay['rects'][q][1]) if q in lay['rects'] else 0 for q in (1, 2, 3)]
                px0 = sum(ws[:part - 1])
                piece = P.crop(px0, 0, r - l, b - t)
                css.append('%s .wg%d:active{background:url(%s) no-repeat}' % (C, part, S.url(piece, key)))
                css.append('%s{background:none}' % INACT('&%s .wg%d:active' % (C, part)))
            wg.append('<i class="wg wg%d" title="%s"></i>' % (part, {1: 'close box', 2: 'zoom box', 3: 'collapse box', 6: 'widget', 7: 'widget'}[part]))
        # grow box
        gb = ''
        if grow and S.cicn(grow[1]):
            G = S.cicn(grow[1]); Gi = S.cicn(grow[0]) or G
            S.used.update({('cicn', grow[0]), ('cicn', grow[1])})
            css.append('%s .grow{right:%dpx;bottom:%dpx;width:%dpx;height:%dpx;background:url(%s)}' % (
                C, W - ct_r, H - ct_b, G.w, G.h, S.url(G, 'grow')))
            css.append('%s{background-image:url(%s)}' % (INACT('&%s .grow' % C), S.url(Gi, 'grow')))
            gb = '<i class="grow"></i>'
        css.append('%s{min-width:%dpx;min-height:%dpx}' % (C, max(s_fixed.get('wt', 0), s_fixed.get('wb', 0), ct_l + W - ct_r), H))
        s.add(*css)
        return dict(key=key, label=label, top=top, bot=bot, left=left, right=right, wg=''.join(wg),
                    grow=gb, W=W, H=H, ct=ct, old=False)

    def _kind_old(s, key):
        """1.x scheme (or none): a frame around the stripes and the close box"""
        S = s.S
        ok = [o for o in OLD_KINDS if o[0] == key] or [OLD_KINDS[0]]
        _, label, sid, aid, iid = ok[0]
        St = S.cicn(sid) or S.img('ppat', sid); Ca = S.cicn(aid); Ci = S.cicn(iid)
        if St is None and Ca is None: St = None
        C = '.k-' + key
        th = max([16] + [x.h + 4 for x in (St, Ca, Ci) if x is not None])
        th = min(th, 40)
        css = ['%s{border:1px solid #000;box-shadow:1px 1px 0 #000}' % C,
               '%s .wt{height:%dpx;flex:0 0 %dpx;border-bottom:1px solid #000;background:#ddd %s;'
               'display:flex;justify-content:center}' % (C, th, th,
                                                        ('url(%s) repeat-x center' % S.url(St, 'stripes')) if St else ''),
               '%s .wt .tt{background:#ddd;padding:0 6px;line-height:%dpx;color:#000}' % (C, th),
               '%s{background:#eee}' % INACT('&%s .wt' % C),
               '%s .wc{background:#fff}' % C]
        if St is not None: S.used.add(('cicn', sid))
        wg = ''
        if Ca:
            S.used.add(('cicn', aid))
            css.append('%s .wg1{left:8px;top:%dpx;width:%dpx;height:%dpx;background:url(%s)}' % (
                C, (th - Ca.h) // 2, Ca.w, Ca.h, S.url(Ca, 'close')))
            css.append('%s{%s}' % (INACT('&%s .wg1' % C),
                                   ('background-image:url(%s)' % S.url(Ci, 'close')) if Ci else 'background:none'))
            wg = '<i class="wg wg1" title="close box"></i>'
        s.add(*css)
        return dict(key=key, label=label, top=('<div class="wt"><span class="tt">@TITLE@</span></div>', True),
                    bot='', left='', right='', wg=wg, grow='', W=120, H=60, ct=(th, 0, 60, 120), old=True)

    def window(s, key, title, body, cls='', style='', wc_cls=''):
        k = s.kind(key)
        if k is None: k = s.kind('doc')
        if k is None: return ''
        top = k['top'][0] if k['top'] else ''
        over = '' if (k['top'] and k['top'][1]) or k['ct'][0] < 12 else '<span class="tt tover">%s</span>' % esc(title)
        if key.endswith('col') or key == 'side': over = '' if key == 'side' else over
        top = top.replace('@TITLE@', esc(title))
        bot = k['bot'][0] if k['bot'] else ''
        return ('<div class="win k-%s %s" tabindex="0" style="%s">%s<div class="wm">%s'
                '<div class="wc %s">%s</div>%s</div>%s%s%s%s</div>' % (
                    k['key'], cls, style, top, k['left'], wc_cls, body, k['right'], bot, k['wg'], k['grow'], over))

# ---- controls --------------------------------------------------------------

def _crop_url(S, i, x, y, w, h, hint='c'):
    im = S.part(i)[0]
    if im is None: return None
    S.used.add(('cicn', i))
    return S.url(im.crop(x, y, w, h), hint)


def ctl_buttons(p):
    S = p.S
    if not S.cicn(-10239): return ''
    tc = S.textcol(-10239, '#000')
    p.add('.pb{%sfont:inherit;color:%s;min-width:69px;padding:0 6px;line-height:14px;cursor:default;'
          'background:none;margin:4px 6px}' % (S.nine(-10239), tc))
    if S.cicn(-10238):
        p.add('.pb:active{%scolor:%s}' % (S.nine(-10238), S.textcol(-10238, tc)))
    if S.cicn(-10240):
        p.add('.pb:disabled{%scolor:%s}' % (S.nine(-10240), S.textcol(-10240, '#888')))
        p.add('%s{%scolor:%s}' % (INACT('& .pb'), S.nine(-10240), S.textcol(-10240, '#888')))
    ring = ''
    R = S.part(-10231)[0]
    if R:
        t, r, b, l = S.insets(R, -10231)
        mid = R.h // 2
        th = next((x for x in range(R.w // 2) if R.get(x, mid)[3] == 0), 3)
        tv = next((y for y in range(R.h // 2) if R.get(R.w // 2, y)[3] == 0), 3)
        p.add('.ring{display:inline-block;%smargin:0 4px}' % S.nine(-10231).replace(' fill', ''),
              '.ring .pb{margin:%dpx %dpx %dpx %dpx}' % (tv - t, th - l, tv - b, th - r))
        if S.cicn(-10230): p.add('.ring:has(.pb:active){%s}' % S.nine(-10230).replace(' fill', ''))
        if S.cicn(-10232): p.add('%s{%s}' % (INACT('& .ring'), S.nine(-10232).replace(' fill', '')))
        ring = '<span class="ring"><button class="pb">OK</button></span>'
    else:
        ring = '<button class="pb">OK</button>'
    return ('<div class="row"><button class="pb">Cancel</button>%s<button class="pb" disabled>Disabled</button></div>'
            % ring)


def ctl_checks(p):
    S = p.S; out = []
    for kind, base, n, typ in (('cb', -9504, 4, 'checkbox'), ('rb', -9492, 3, 'radio')):
        im = S.part(base + 1)[0]
        if not im: continue
        w, h = im.w, im.h
        p.add('.%s{display:inline-flex;align-items:center;gap:5px;margin:3px 10px 3px 0}'
              '.%s input{position:absolute;opacity:0;width:0;height:0}'
              '.%s i{flex:0 0 %dpx;height:%dpx;background:url(%s)}' % (kind, kind, kind, w, h, S.u('cicn', base + 1)))
        def st(state, idx):
            u = S.u('cicn', idx)
            return u and '.%s%s{background-image:url(%s)}' % (kind, state, u)
        rules = [st(':active i', base + 2), st(' input:checked+i', base + 4),
                 st(':active input:checked+i', base + 5), st('.mx i', base + 7), st('.mx:active i', base + 8)]
        if n == 4:
            rules += [st('.tr input:checked+i', base + 10), st('.tr:active input:checked+i', base + 11)]
        p.add(*[r for r in rules if r])
        for sel, idx in (('& .%s i', base), ('& .%s input:checked+i', base + 3), ('& .%s.mx i', base + 6),
                         ('& .%s.dis i', base)):
            u = S.u('cicn', idx)
            if u: p.add('%s{background-image:url(%s)}' % (INACT(sel % kind), u))
        if S.u('cicn', base): p.add('.%s.dis i{background-image:url(%s)}.%s.dis{color:#888}' % (kind, S.u('cicn', base), kind))
        if S.u('cicn', base + 3): p.add('.%s.dis input:checked+i{background-image:url(%s)}' % (kind, S.u('cicn', base + 3)))
        g = p.nid('g')
        if typ == 'checkbox':
            out.append('<div class="row"><label class="cb"><input type="checkbox" checked><i></i>Checked</label>'
                       '<label class="cb"><input type="checkbox"><i></i>Empty</label>'
                       '<label class="cb mx"><input type="checkbox"><i></i>Mixed</label>'
                       '<label class="cb tr"><input type="checkbox" checked><i></i>Traditional</label>'
                       '<label class="cb dis"><input type="checkbox" disabled><i></i>Disabled</label></div>')
        else:
            out.append('<div class="row"><label class="rb"><input type="radio" name="%s" checked><i></i>On</label>'
                       '<label class="rb"><input type="radio" name="%s"><i></i>Off</label>'
                       '<label class="rb mx"><input type="radio" name="%s_m"><i></i>Mixed</label>'
                       '<label class="rb dis"><input type="radio" disabled><i></i>Disabled</label></div>' % (g, g, g))
    return ''.join(out)


def ctl_bevels(p):
    S = p.S; out = []
    for sz, base in (('small', -10176), ('normal', -10167), ('large', -10158)):
        if not S.cicn(base + 1): continue
        c = 'bv-' + sz
        tc = S.textcol(base + 1, '#000')
        p.add('.%s{display:inline-block;margin:3px}.%s input{position:absolute;opacity:0;width:0}'
              '.%s span{display:inline-block;%scolor:%s;padding:%s;min-width:20px;text-align:center}' % (
                  c, c, c, S.nine(base + 1), tc, {'small': '0 4px', 'normal': '2px 8px', 'large': '6px 12px'}[sz]))
        for sel, idx in ((':active span', 2), (' input:checked+span', 4), (':active input:checked+span', 5),
                         ('.mx span', 7), ('.mx:active span', 8), ('.dis span', 0),
                         ('.dis input:checked+span', 3), ('.mx.dis span', 6)):
            if S.cicn(base + idx):
                p.add('.%s%s{%scolor:%s}' % (c, sel, S.nine(base + idx), S.textcol(base + idx, tc)))
        for sel, idx in (('& .%s span' % c, 0), ('& .%s input:checked+span' % c, 3), ('& .%s.mx span' % c, 6)):
            if S.cicn(base + idx): p.add('%s{%s}' % (INACT(sel), S.nine(base + idx)))
        out.append('<label class="%s"><input type="checkbox"><span>%s</span></label>'
                   '<label class="%s"><input type="checkbox" checked><span>On</span></label>'
                   '<label class="%s mx"><input type="checkbox"><span>Mixed</span></label>'
                   '<label class="%s dis"><input type="checkbox" disabled><span>Off</span></label>' % (
                       c, sz.capitalize(), c, c, c))
    return '<div class="row">%s</div>' % ''.join(out) if out else ''


def ctl_menu_css(p):
    """menu bar, pull-down menus, popup (solo) menus"""
    S = p.S
    mb = S.part(-12240)[0] or S.part(-12288)[0]
    mbid = -12240 if S.part(-12240)[0] else -12288
    h = mb.h if mb else 20
    if mb and mb.h >= 16:
        p.add('.menubar{%s}' % S.hbar(mbid, mb))
        h = mb.h
    elif mb:
        p.add('.menubar{background:url(%s) 0 0/100%% 100%%}' % S.u('cicn', mbid))
    elif S.has('ppat', -12240) or S.has('ppat', -12288):
        p.add('.menubar{%sheight:%dpx}' % (S.bg(-12240, ('ppat',)) or S.bg(-12288, ('ppat',)), h))
    p.add('.menubar{line-height:%dpx;height:%dpx}.menubar>li>span{line-height:%dpx}.desk{padding-top:%dpx}' % (
        h, h, h, h + 14))
    tcol = S.textcol(-12239) or S.textcol(-12240) or '#000'
    p.add('.menubar>li>span{color:%s}' % tcol)
    if S.cicn(-12239): p.add('.menubar>li>span{%s}' % S.hbar(-12239))
    sel = -12238 if S.cicn(-12238) else (-12236 if S.cicn(-12236) else None)
    if sel:
        p.add('.menubar>li:hover>span,.menubar>li:focus-within>span{%scolor:%s}' % (
            S.hbar(sel), S.textcol(sel, '#fff')))
    elif S.has('ppat', -12238):
        p.add('.menubar>li:hover>span,.menubar>li:focus-within>span{%s}' % S.bg(-12238, ('ppat',)))
    # pull-down
    pd = S.part(-12237)[0]
    if pd:
        p.add('.menubar ul{%scolor:%s}' % (S.nine(-12237), S.textcol(-12237, '#000')))
    elif S.has('ppat', -12237):
        p.add('.menubar ul{%s}' % S.bg(-12237, ('ppat',)))
    hi = S.part(-12236)[0]
    if hi:
        p.add('.menubar ul li:not(.sep):not(.dis):hover{%scolor:%s}' % (S.nine(-12236), S.textcol(-12236, '#fff')))
    dv = S.part(-12235)[0]
    if dv:
        p.add('.menubar ul li.sep{height:%dpx;padding:0;background:url(%s) repeat-x center}' % (
            dv.h, S.common_strip(-12235)))
    # the menu shadow: dark parts of a white picture, around a black outline
    sh = S.cicn(-12227)
    if sh:
        dark = [(x, y) for y in range(sh.h) for x in range(sh.w) if lum(sh.get(x, y)) < 30]
        if dark:
            x0 = min(x for x, y in dark); x1 = max(x for x, y in dark)
            y0 = min(y for x, y in dark); y1 = max(y for x, y in dark)
            sm = Img(sh.w, sh.h)
            for y in range(sh.h):
                for x in range(sh.w):
                    inside = x0 <= x <= x1 and y0 <= y <= y1
                    a = 0 if inside else 255 - lum(sh.get(x, y))
                    sm.put(x, y, (0, 0, 0, a))
            S.used.add(('cicn', -12227))
            t, l, b, r = y0, x0, sh.h - 1 - y1, sh.w - 1 - x1
            p.add('.menubar ul::before,.solo::before{content:"";position:absolute;inset:0;z-index:-1;pointer-events:none;'
                  'border-style:solid;border-width:%dpx %dpx %dpx %dpx;border-image:url(%s) %d %d %d %d;'
                  'border-image-outset:%dpx %dpx %dpx %dpx}' % (
                      t, r, b, l, S.url(sm, 'shadow'), t, r, b, l, t, r, b, l))
            p.add('.menubar ul,.solo{outline:1px solid #000}')
    # highlight colours to choose from
    hl = [(j, -12287 + j, c) for j, c in enumerate(COLOURS) if S.cicn(-12287 + j)] + \
         [(8 + j, -12256 + j, c) for j, c in enumerate(COLOURS2) if S.cicn(-12256 + j)]
    for j, i, c in hl:
        p.add('body:has(#hl%d:checked) .menubar ul li:not(.sep):not(.dis):hover,'
              'body:has(#hl%d:checked) .solo label:hover{%scolor:%s}' % (j, j, S.nine(i), S.textcol(i, '#fff')))
    # application menu grabber
    gr = S.part(-12231)[0]
    if gr:
        p.add('.grab{width:%dpx;height:%dpx;background:url(%s);margin-left:auto;align-self:center}' % (
            gr.w, gr.h, S.u('cicn', -12231)))
        if S.cicn(-12230): p.add('.grab:active{background-image:url(%s)}' % S.u('cicn', -12230))
    # solo (popup) menus
    so = -12234 if S.cicn(-12234) else -12237
    if S.cicn(so):
        p.add('.solo{%scolor:%s}' % (S.nine(so), S.textcol(so, '#000')))
    elif S.has('ppat', -12234):
        p.add('.solo{%s}' % S.bg(-12234, ('ppat',)))
    ss = -12233 if S.cicn(-12233) else -12236
    if S.cicn(ss):
        p.add('.solo label:hover{%scolor:%s}' % (S.nine(ss), S.textcol(ss, '#fff')))
    if S.cicn(-12232):
        p.add('.solo hr{border:0;height:%dpx;background:url(%s) repeat-x center}' % (
            S.cicn(-12232).h, S.common_strip(-12232)))
    return hl


def menubar_html(p, hl):
    S = p.S
    ic = S.cicn(-14305)
    apple = ('<img src="%s" alt="" style="height:16px;vertical-align:middle">' % S.u('cicn', -14305)) if ic else '&#10035;'
    menus = [(apple, ['About This Scheme…', '-', 'Chooser', 'Control Panels', 'Kaleidoscope']),
             ('File', ['New Folder', 'Open', 'Print', 'Close Window', '-', 'Get Info', '!Label', 'Duplicate',
                       'Make Alias', '-', 'Find…']),
             ('Edit', ['Undo', '-', 'Cut', 'Copy', 'Paste', 'Clear', 'Select All', '-', 'Show Clipboard']),
             ('View', ['as Icons', 'as Buttons', 'as List', '-', 'Clean Up', 'Arrange']),
             ('Special', ['Empty Trash…', 'Eject', '-', 'Restart', 'Shut Down'])]
    out = []
    for title, items in menus:
        li = ''.join('<li class="sep"></li>' if it == '-' else
                     '<li class="dis">%s</li>' % esc(it[1:]) if it.startswith('!') else
                     '<li tabindex="-1">%s</li>' % esc(it) for it in items)
        out.append('<li tabindex="0"><span>%s</span><ul>%s</ul></li>' % (title, li))
    grab = '<i class="grab"></i>' if S.cicn(-12231) else ''
    return '<ul class="menubar">%s<li class="clock"><span>12:00 PM</span></li>%s</ul>' % (''.join(out), grab)


def ctl_popups(p):
    S = p.S
    tx = S.part(-8207)[0]; ar = S.part(-8204)[0]
    if not tx or not ar: return ''
    tc = S.textcol(-8207, '#000')
    p.add('.pop{display:inline-block;position:relative;margin:4px 8px 4px 0}.pop summary{display:flex;list-style:none;cursor:default}'
          '.pop summary::-webkit-details-marker{display:none}'
          '.pop .pt{%scolor:%s;min-width:70px;padding:0 4px;line-height:%dpx}' % (S.nine(-8207), tc, max(12, tx.h - 6)),
          '.pop .pa{position:relative;flex:0 0 %dpx;height:%dpx;background:url(%s)}' % (ar.w, ar.h, S.u('cicn', -8204)),
          '.pop[open] .pt,.pop summary:active .pt{%scolor:%s}' % (S.nine(-8206) if S.cicn(-8206) else '', S.textcol(-8206, tc)),
          '.pop .solo{position:absolute;left:0;top:100%%;z-index:50;min-width:100%%}')
    if S.cicn(-8203): p.add('.pop[open] .pa,.pop summary:active .pa{background-image:url(%s)}' % S.u('cicn', -8203))
    if S.cicn(-8208): p.add('%s{%scolor:%s}' % (INACT('& .pop .pt'), S.nine(-8208), S.textcol(-8208, '#888')))
    if S.cicn(-8205): p.add('%s{background-image:url(%s)}' % (INACT('& .pop .pa'), S.u('cicn', -8205)))
    gl = S.part(-8198)[0]
    if gl:
        p.add('.pop .pa::after{content:"";position:absolute;left:50%%;top:50%%;width:%dpx;height:%dpx;'
              'margin:-%dpx 0 0 -%dpx;background:url(%s)}' % (gl.w, gl.h, gl.h // 2, gl.w // 2, S.u('cicn', -8198)))
        if S.cicn(-8197): p.add('.pop[open] .pa::after{background-image:url(%s)}' % S.u('cicn', -8197))
        if S.cicn(-8199): p.add('%s{background-image:url(%s)}' % (INACT('& .pop .pa::after'), S.u('cicn', -8199)))
    ao = S.part(-8201)[0]
    arrow_only = ''
    if ao:
        p.add('.popa summary{width:%dpx;height:%dpx;background:url(%s)}' % (ao.w, ao.h, S.u('cicn', -8201)))
        if S.cicn(-8200): p.add('.popa[open] summary,.popa summary:active{background-image:url(%s)}' % S.u('cicn', -8200))
        if S.cicn(-8202): p.add('%s{background-image:url(%s)}' % (INACT('& .popa summary'), S.u('cicn', -8202)))
        arrow_only = ('<details class="pop popa"><summary></summary><div class="solo"><label>Small</label>'
                      '<label>Medium</label><label>Large</label></div></details>')
    g = p.nid('pp')
    opts = ['Charcoal', 'Chicago', 'Geneva', 'Monaco', 'Palatino']
    rules = ['.pop:has(#%s_%d:checked) .pt::after{content:"%s"}' % (g, j, o) for j, o in enumerate(opts)]
    p.add('.solo input{display:none}', *rules)
    items = ''.join('<label><input type="radio" name="%s" id="%s_%d"%s>%s</label>%s' % (
        g, g, j, ' checked' if j == 0 else '', o, '<hr>' if j == 2 else '') for j, o in enumerate(opts))
    return ('<div class="row"><details class="pop"><summary><span class="pt"></span><span class="pa"></span></summary>'
            '<div class="solo">%s</div></details>%s</div>' % (items, arrow_only))


def ctl_little_arrows(p):
    S = p.S
    la = S.part(-10047)[0]
    if not la: return ''
    p.add('.la{display:inline-flex;flex-direction:column;vertical-align:middle;width:%dpx;height:%dpx;background:url(%s)}'
          '.la b{flex:1}' % (la.w, la.h, S.u('cicn', -10047)))
    if S.cicn(-10046): p.add('.la:has(.up:active){background-image:url(%s)}' % S.u('cicn', -10046))
    if S.cicn(-10045): p.add('.la:has(.dn:active){background-image:url(%s)}' % S.u('cicn', -10045))
    if S.cicn(-10048): p.add('%s{background-image:url(%s)}' % (INACT('& .la'), S.u('cicn', -10048)))
    return ('<div class="row">Copies: <span class="field">12</span> <span class="la"><b class="up"></b>'
            '<b class="dn"></b></span></div>')


def ctl_disclosure_css(p):
    S = p.S
    r = S.part(-10111)[0]
    if not r: return
    p.add('.dt>summary{list-style:none;cursor:default;display:flex;align-items:center;gap:4px}'
          '.dt>summary::-webkit-details-marker{display:none}'
          '.dt>summary::before{content:"";flex:0 0 %dpx;height:%dpx;background:url(%s)}' % (r.w, r.h, S.u('cicn', -10111)),
          '.dt>.inner{padding-left:%dpx}' % (r.w + 4))
    if S.cicn(-10110): p.add('.dt>summary:active::before{background-image:url(%s)}' % S.u('cicn', -10110))
    if S.cicn(-10103): p.add('.dt[open]>summary::before{background-image:url(%s)}' % S.u('cicn', -10103))
    if S.cicn(-10102): p.add('.dt[open]>summary:active::before{background-image:url(%s)}' % S.u('cicn', -10102))
    if S.cicn(-10112): p.add('%s{background-image:url(%s)}' % (INACT('& .dt>summary::before'), S.u('cicn', -10112)))
    if S.cicn(-10104): p.add('%s{background-image:url(%s)}' % (INACT('& .dt[open]>summary::before'), S.u('cicn', -10104)))
    steps = [S.u('cicn', i) for i in (-10109, -10108, -10107) if S.cicn(i)]
    if steps and S.cicn(-10103):
        fr = ''.join('%d%%{background-image:url(%s)}' % (j * 100 // (len(steps) + 1), u) for j, u in enumerate(steps))
        p.add('@keyframes dt-open{%s100%%{background-image:url(%s)}}' % (fr, S.u('cicn', -10103)),
              '.dt[open]>summary::before{animation:dt-open .15s steps(1)}')


def ctl_scroll_css(p):
    """real scroll bars (WebKit: Safari, Chrome) drawn with the scheme"""
    S = p.S

    def one(cls, vids, hids, vthumb, hthumb, double=False):
        rules = []
        for ori, ids, thumb in (('vertical', vids, vthumb), ('horizontal', hids, hthumb)):
            dis, empty, norm, pres = ids
            N = S.part(norm)[0]
            if not N: continue
            P = S.part(pres)[0] or N; D = S.part(dis)[0] or N
            vert = ori == 'vertical'
            L = N.h if vert else N.w
            a, b = S._run([N.row(y) if vert else N.col(y) for y in range(L)])
            if b - a < 2: a, b = L // 3, 2 * L // 3
            A1, A2 = a, L - 1 - b
            thick = N.w if vert else N.h
            rules.append('%s::-webkit-scrollbar{%s:%dpx}' % (cls, 'width' if vert else 'height', thick))

            def piece(img, start, length, hint):
                return S.url(img.crop(0, start, img.w, length) if vert else img.crop(start, 0, length, img.h), hint)

            dim = 'height' if vert else 'width'
            starts = (piece(N, 0, A1, 'sb'), piece(P, 0, A1, 'sb'), piece(D, 0, A1, 'sb'))
            ends = (piece(N, L - A2, A2, 'sb'), piece(P, L - A2, A2, 'sb'), piece(D, L - A2, A2, 'sb'))
            track = (piece(N, a + (b - a) // 2, 1, 'sb'), piece(D, a + (b - a) // 2, 1, 'sb'))
            rep = 'repeat-y' if vert else 'repeat-x'
            B = cls + '::-webkit-scrollbar-button:' + ori
            if not double:
                rules += ['%s:start:decrement,%s:end:increment{display:block;%s:%dpx}' % (B, B, dim, A1),
                          '%s:end:increment{%s:%dpx}' % (B, dim, A2),
                          '%s:start:increment,%s:end:decrement{display:none}' % (B, B),
                          '%s:start:decrement{background:url(%s)}' % (B, starts[0]),
                          '%s:start:decrement:active{background-image:url(%s)}' % (B, starts[1]),
                          '%s:end:increment{background:url(%s)}' % (B, ends[0]),
                          '%s:end:increment:active{background-image:url(%s)}' % (B, ends[1])]
                inact = [('%s:start:decrement', starts[2]), ('%s:end:increment', ends[2])]
            else:   # both arrows at the end: the end part of the picture, cut in two
                h1 = A2 // 2; h2 = A2 - h1
                e1 = (piece(N, L - A2, h1, 'sb'), piece(P, L - A2, h1, 'sb'), piece(D, L - A2, h1, 'sb'))
                e2 = (piece(N, L - h2, h2, 'sb'), piece(P, L - h2, h2, 'sb'), piece(D, L - h2, h2, 'sb'))
                rules += ['%s:start:decrement,%s:start:increment{display:none}' % (B, B),
                          '%s:end:decrement{display:block;%s:%dpx;background:url(%s)}' % (B, dim, h1, e1[0]),
                          '%s:end:increment{display:block;%s:%dpx;background:url(%s)}' % (B, dim, h2, e2[0]),
                          '%s:end:decrement:active{background-image:url(%s)}' % (B, e1[1]),
                          '%s:end:increment:active{background-image:url(%s)}' % (B, e2[1])]
                inact = [('%s:end:decrement', e1[2]), ('%s:end:increment', e2[2])]
            rules.append('%s::-webkit-scrollbar-track:%s{background:url(%s) %s}' % (cls, ori, track[0], rep))
            T = S.part(thumb)[0]
            if T:
                rules.append('%s::-webkit-scrollbar-thumb:%s{%s%s:%dpx}' % (
                    cls, ori, S.nine(thumb, T), 'min-height' if vert else 'min-width', T.h if vert else T.w))
                pt = thumb + 1
                if S.cicn(pt): rules.append('%s::-webkit-scrollbar-thumb:%s:active{%s}' % (cls, ori, S.nine(pt)))
                if vert:
                    tvars = [(j, -9472 + 4 * j) for j in range(10) if S.cicn(-9472 + 4 * j)]
                else:
                    tvars = [(j, -9470 + 4 * j) for j in range(10) if S.cicn(-9470 + 4 * j)]
                if 'small' not in cls:
                    for j, ti in tvars:
                        rules.append('body:has(#th%d:checked) %s::-webkit-scrollbar-thumb:%s{%s}' % (j, cls, ori, S.nine(ti)))
                        if S.cicn(ti + 1):
                            rules.append('body:has(#th%d:checked) %s::-webkit-scrollbar-thumb:%s:active{%s}' % (
                                j, cls, ori, S.nine(ti + 1)))
            for sel, u in inact:
                rules.append('%s{background-image:url(%s)}' % (INACT('& ' + sel % B), u))
            rules.append('%s{background-image:url(%s)}' % (
                INACT('& %s::-webkit-scrollbar-track:%s' % (cls, ori)), track[1]))
            rules.append('%s{border-image:none;background:none;border-color:transparent}' % (
                INACT('& %s::-webkit-scrollbar-thumb:%s' % (cls, ori))))
        rules.append('%s::-webkit-scrollbar-corner{background:#ddd}' % cls)
        p.add(*rules)

    one('.sc', (-8280, -8279, -8278, -8277), (-8288, -8287, -8286, -8285), -10208, -10206)
    if S.cicn(-8274): one('.sc2', (-8276, -8275, -8274, -8273), (-8284, -8283, -8282, -8281), -10208, -10206, True)
    if S.cicn(-8260): one('.sc-small', (-8262, -8261, -8260, -8259), (-8270, -8269, -8268, -8267), -8252, -8250)


def ctl_sliders(p):
    S = p.S; out = []
    for key, label, tr, th, ticks, vert in SLIDERS:
        T = S.part(tr[1])[0]; TH = S.cicn(th)
        if not T or not TH: continue
        S.used.add(('cicn', th))
        n = 4
        tw, thh = (TH.w, TH.h // n) if TH.h >= TH.w else (TH.w // n, TH.h)
        stacked = TH.h >= TH.w
        frames = [S.url(TH.crop(0, j * thh, tw, thh) if stacked else TH.crop(j * tw, 0, tw, TH.h), 'thumb')
                  for j in range(n)]
        t, r, b, l = S.insets(T, tr[1])
        c = '.sl-' + key
        thick = T.w if vert else T.h
        if vert:
            base = ('%s{-webkit-appearance:none;appearance:none;background:none;writing-mode:vertical-lr;direction:rtl;'
                    'width:%dpx;height:140px;margin:0 6px}' % (c, max(tw, thick)))
            track = 'width:%dpx;height:100%%;box-sizing:border-box;%s' % (thick, S.nine(tr[1], T))
            mt = 'margin-left:%dpx' % ((thick - tw) // 2 - l)
        else:
            base = ('%s{-webkit-appearance:none;appearance:none;background:none;width:160px;height:%dpx;margin:6px 0}'
                    % (c, max(thh, thick)))
            track = 'height:%dpx;box-sizing:border-box;%s' % (thick, S.nine(tr[1], T))
            mt = 'margin-top:%dpx' % ((thick - thh) // 2 - t)
        thumb = 'width:%dpx;height:%dpx;border:0;border-radius:0;background:url(%s);%s' % (tw, thh, frames[1], mt)
        p.add(base,
              '%s::-webkit-slider-runnable-track{%s}' % (c, track),
              '%s::-moz-range-track{%s}' % (c, track),
              '%s::-webkit-slider-thumb{-webkit-appearance:none;%s}' % (c, thumb),
              '%s::-moz-range-thumb{%s}' % (c, thumb.replace(mt, '')),
              '%s:active::-webkit-slider-thumb{background-image:url(%s)}' % (c, frames[2]),
              '%s:active::-moz-range-thumb{background-image:url(%s)}' % (c, frames[2]))
        if S.cicn(tr[2]):
            p.add('%s:active::-webkit-slider-runnable-track{%s}' % (c, S.nine(tr[2])))
        if S.cicn(tr[0]):
            p.add('%s{%s}' % (INACT('& %s::-webkit-slider-runnable-track' % c), S.nine(tr[0])),
                  '%s{background-image:url(%s)}' % (INACT('& %s::-webkit-slider-thumb' % c), frames[0]))
        tk = ''
        if ticks and S.cicn(ticks[1]):
            K = S.cicn(ticks[1])
            p.add('.tk-%s{%s:%dpx;%s:%dpx;background:url(%s) space;margin:%s}' % (
                key, 'height' if vert else 'width', 140 if vert else 160 - tw + K.w,
                'width' if vert else 'height', K.w if vert else K.h, S.u('cicn', ticks[1]),
                '%dpx 0' % (tw // 2 - K.h // 2) if vert else '0 %dpx' % (tw // 2 - K.w // 2)))
            if S.cicn(ticks[0]): p.add('%s{background-image:url(%s)}' % (INACT('& .tk-%s' % key), S.u('cicn', ticks[0])))
            tk = '<i class="tk-%s"></i>' % key
        if vert:
            first, second = (tk, '') if key == 'left' else ('', tk)
            out.append('<div class="slv" title="%s">%s<input type="range" class="sl-%s" value="60">%s</div>' % (
                esc(label), first, key, second))
        else:
            first, second = (tk, '') if key == 'up' else ('', tk)
            out.append('<div class="slh" title="%s">%s<input type="range" class="sl-%s" value="40">%s</div>' % (
                esc(label), first, key, second))
    p.add('.slh{display:flex;flex-direction:column;margin:2px 10px 2px 0}.slv{display:inline-flex;margin:4px 8px}'
          '.slh i,.slv i{display:block}')
    hs = ''.join(x for x in out if 'slh' in x); vs = ''.join(x for x in out if 'slv' in x)
    return '<div class="row" style="align-items:flex-start"><div>%s</div><div style="display:flex">%s</div></div>' % (hs, vs) if out else ''


def ctl_progress(p):
    S = p.S
    F = S.part(-10080)[0]; fill = S.part(-10079)[0]; track = S.part(-10078)[0]
    old = False
    if not fill:
        track = S.part(-10224)[0]; fill = S.part(-10223)[0]; F = None; old = True
        if not track and not fill: return ''
    h = (F.h if F else (track.h if track else fill.h))
    if F:
        t, r, b, l = S.insets(F, -10080)
        p.add('.pg{display:block;width:200px;height:%dpx;box-sizing:border-box;margin:4px 0;position:relative;%s}' % (
            h, S.nine(-10080, F).replace(' fill', '')))
    else:
        p.add('.pg{display:block;width:200px;height:%dpx;margin:4px 0;position:relative;border:1px solid #000}' % h)
    tid = -10224 if old else -10078
    fid = -10223 if old else -10079
    p.add('.pg{background:url(%s) repeat-x center}' % S.u('cicn', tid) if track else '.pg{background:#ddd}',
          '.pg>i{display:block;height:100%%;background:url(%s) repeat-x center}' % S.u('cicn', fid))
    if F and S.cicn(-10077):
        p.add('%s{%s}' % (INACT('& .pg'), S.nine(-10077).replace(' fill', '')))
    if S.cicn(-10075): p.add('%s{background-image:url(%s)}' % (INACT('& .pg'), S.u('cicn', -10075)))
    if S.cicn(-10076): p.add('%s{background-image:url(%s)}' % (INACT('& .pg>i'), S.u('cicn', -10076)))
    # colours to choose from
    pv = [(j, -10223 + j) for j in range(8) if S.cicn(-10223 + j)] + [(8 + j, -10074 + j) for j in range(4) if S.cicn(-10074 + j)]
    for j, i in pv:
        p.add('body:has(#pc%d:checked) .pg>i{background-image:url(%s)}' % (j, S.u('cicn', i)))
    # barber pole: the first indeterminate pattern there is
    bp = None
    for i in (-10064, -10080, -10070, -10069):
        if S.has('ppat', i): bp = i; break
    if bp is not None:
        B = S.img('ppat', bp); u = S.u('ppat', bp)
        p.add('@keyframes barber{to{background-position:%dpx 0}}' % B.w,
              '.pg.ind>i{width:100%%;background:url(%s) repeat;animation:barber .6s linear infinite}' % u)
        for j, i in enumerate(range(-10063, -10056)):
            if S.has('ppat', i):
                p.add('body:has(#pc%d:checked) .pg.ind>i{background-image:url(%s)}' % (j + 1, S.u('ppat', i)))
    return ('<div class="pg"><i style="width:25%"></i></div><div class="pg"><i style="width:70%"></i></div>'
            '<div class="pg ind"><i></i></div>')


def ctl_tabs(p):
    S = p.S; out = []
    for sz, rear, front, pane in (('L', -9983, -9980, -9977), ('S', -9975, -9972, -9969)):
        R = S.part(rear)[0]
        if not R: continue
        c = '.tabs-' + sz
        p.add('%s{margin:6px 0}%s>input{display:none}%s>label{display:inline-block;vertical-align:bottom;%s'
              'color:%s;padding:0 10px;line-height:%dpx;cursor:default;margin-right:-2px;position:relative;z-index:1}' % (
                  c, c, c, S.nine(rear, R), S.textcol(rear, '#000'), max(10, R.h - 8)))
        if S.cicn(rear + 1): p.add('%s>label:active{%s}' % (c, S.nine(rear + 1)))
        if S.cicn(front): p.add('%s>input:checked+label{%scolor:%s;z-index:2}' % (c, S.nine(front), S.textcol(front, '#000')))
        if S.cicn(rear - 1): p.add('%s>label.dis{%scolor:#888}' % (c, S.nine(rear - 1)))
        if S.cicn(rear - 1): p.add('%s{%s}' % (INACT('& %s>label' % c), S.nine(rear - 1)))
        if S.cicn(front - 1): p.add('%s{%s}' % (INACT('& %s>input:checked+label' % c), S.nine(front - 1)))
        if S.cicn(pane):
            p.add('%s>.pane{%smin-height:60px;padding:8px;margin-top:-3px}' % (c, S.nine(pane)))
            if S.cicn(pane - 1): p.add('%s{%s}' % (INACT('& %s>.pane' % c), S.nine(pane - 1)))
        else:
            p.add('%s>.pane{border:1px solid #888;min-height:60px;padding:8px}' % c)
        g = p.nid('t')
        names = ['General', 'Fonts', 'Sound'] if sz == 'L' else ['Small', 'Tabs', 'Here']
        p.add('%s>.pane>div{display:none}' % c,
              *['%s:has(#%s%d:checked)>.pane>.p%d{display:block}' % (c, g, j, j) for j in range(3)])
        labels = ''.join('<input type="radio" name="%s" id="%s%d"%s><label for="%s%d">%s</label>' % (
            g, g, j, ' checked' if j == 0 else '', g, j, n) for j, n in enumerate(names))
        labels += '<label class="dis">Disabled</label>'
        panes = ''.join('<div class="p%d">%s</div>' % (j, t) for j, t in enumerate(
            ['The %s tab is showing.' % names[0], 'This is the %s tab.' % names[1], 'And the %s tab.' % names[2]]))
        out.append('<div class="tabs-%s">%s<div class="pane">%s</div></div>' % (sz, labels, panes))
    return ''.join(out)


def ctl_placard(p):
    S = p.S
    if not S.cicn(-9791): return ''
    p.add('.plac{display:inline-block;%scolor:%s;padding:0 6px;line-height:12px;font-size:10px;cursor:default}' % (
        S.nine(-9791), S.textcol(-9791, '#000')))
    if S.cicn(-9790): p.add('.plac:active{%s}' % S.nine(-9790))
    if S.cicn(-9792): p.add('%s{%scolor:#888}' % (INACT('& .plac'), S.nine(-9792)))
    return '<span class="plac">5 items, 118 MB available</span>'


def ctl_list(p):
    """Finder list view: header, sort column, list colours, divider lines, disclosure triangles"""
    S = p.S
    hd = S.part(-9567)[0]
    if hd: p.add('.lst .hd span{%scolor:%s}' % (S.nine(-9567, hd), S.textcol(-9567, '#000')))
    elif S.has('ppat', -9567): p.add('.lst .hd span{%s}' % S.bg(-9567, ('ppat',)))
    if S.cicn(-9568): p.add('%s{%s}' % (INACT('& .lst .hd span'), S.nine(-9568)))
    p.add('.lst .hd span.sort{font-weight:bold}')
    bgs = S.bg(-9550) ; srt = S.bg(-9549)
    if bgs: p.add('.lst .rows{%s}' % bgs)
    if srt: p.add('.lst .c1{%s}' % srt)
    dv = S.u('cicn', -9548) or S.u('ppat', -9548)
    if dv: p.add('.lst .r{background:url(%s) repeat-x bottom}' % dv)
    icons = [i for i in (-4000, -3997, -3998, -3993, -3987) if S.cicn(i)]
    def ic(j):
        if not icons: return ''
        return '<img src="%s" alt="">' % S.u('cicn', icons[j % len(icons)])
    rows = [('System Folder', '—', 'folder', 1), ('Applications', '—', 'folder', 0),
            ('Read Me', '12 K', 'document', 0), ('Kaleidoscope Schemes', '—', 'folder', 1)]
    out = []
    for j, (n, sz, kd, sub) in enumerate(rows):
        cells = '<span class="c0">%s %s</span><span class="c1">Today, 9:41 AM</span><span class="c2">%s</span><span class="c3">%s</span>' % (ic(j), esc(n), sz, kd)
        if sub:
            inner = ''.join('<div class="r"><span class="c0">%s %s</span><span class="c1">Yesterday</span>'
                            '<span class="c2">%s</span><span class="c3">document</span></div>' % (ic(j + k + 1), x, s2)
                            for k, (x, s2) in enumerate([('Finder', '1.3 MB'), ('System', '6.1 MB')]))
            out.append('<details class="dt" %s><summary class="r">%s</summary><div class="inner">%s</div></details>' % (
                'open' if j == 0 else '', cells, inner))
        else:
            out.append('<div class="r" style="padding-left:%dpx">%s</div>' % ((S.cicn(-10111).w + 4) if S.cicn(-10111) else 0, cells))
    return ('<div class="lst"><div class="hd"><span class="c0">Name</span><span class="c1 sort">Date Modified</span>'
            '<span class="c2">Size</span><span class="c3">Kind</span></div><div class="rows">%s</div></div>' % ''.join(out))

# ---- putting it together ---------------------------------------------------

BASE_CSS = '''
*{box-sizing:content-box}
html,body{margin:0;padding:0}
body{font:12px/1.35 Charcoal,"Charcoal CY",Chicago,Geneva,"Lucida Grande",Verdana,sans-serif;color:#000;background:#669}
img,b,i{image-rendering:pixelated}
.desk{position:relative;min-height:100vh;padding:34px 18px 18px;display:flex;flex-wrap:wrap;gap:22px;align-items:flex-start;align-content:flex-start;box-sizing:border-box}
.menubar{position:fixed;top:0;left:0;right:0;z-index:100;display:flex;margin:0;padding:0 8px;list-style:none;background:#ddd;user-select:none;box-sizing:border-box}
.menubar>li{position:relative}
.menubar>li>span{display:block;padding:0 9px;cursor:default;white-space:nowrap}
.menubar>li:focus{outline:none}
.menubar ul{display:none;position:absolute;left:0;top:100%;min-width:170px;margin:0;padding:2px 0;list-style:none;background:#eee;z-index:101}
.menubar>li:hover>ul,.menubar>li:focus-within>ul{display:block}
.menubar ul li{padding:1px 16px;white-space:nowrap;cursor:default}
.menubar ul li:focus{outline:none}
.menubar ul li.dis{color:#888}
.menubar ul li.sep{height:6px;padding:0}
.menubar .clock{margin-left:auto}
.solo{display:flex;flex-direction:column;background:#eee;padding:2px 0;position:relative;z-index:1}
.solo label{padding:1px 14px;white-space:nowrap;cursor:default}
.solo hr{margin:2px 0}
.win{position:relative;display:flex;flex-direction:column;outline:none;flex:0 0 auto;align-self:flex-start}
.win:focus-within{z-index:5}
.wm{display:flex;flex:1 1 auto;min-height:0}
.wc{flex:1 1 auto;min-width:0;position:relative;padding:10px}
.wc.flush{padding:0}
.wt b,.wb b,.wl b,.wr b{display:block}
.tslot{overflow:hidden;white-space:nowrap;text-align:center;padding:0 6px}
.tt{font-weight:bold;white-space:nowrap;user-select:none}
.tover{position:absolute;left:0;right:0;top:0;text-align:center;pointer-events:none}
.wg,.grow{position:absolute;display:block}
.row{display:flex;flex-wrap:wrap;align-items:center;margin:4px 0}
.field{display:inline-block;background:#fff;border:1px solid #666;box-shadow:inset 1px 1px #aaa;padding:0 4px;min-width:30px}
h3{font-size:12px;margin:10px 0 4px}
.lst .hd{display:flex}.lst .hd span,.lst .r span{padding:0 6px;white-space:nowrap;overflow:hidden}
.lst .hd span{line-height:16px;border-right:1px solid rgba(0,0,0,.25)}
.lst .r{display:flex;line-height:20px;cursor:default}
.lst .c0{flex:0 0 190px}.lst .c1{flex:0 0 120px}.lst .c2{flex:0 0 50px}.lst .c3{flex:1 0 70px}
.lst .r img{vertical-align:middle;height:16px}
.lst summary.r{list-style:none}.lst summary.r::-webkit-details-marker{display:none}
.lst .rows{background:#fff}
.sc,.sc2,.sc-small{overflow:scroll;background:#fff}
.scroll-text p{margin:0 0 8px;width:520px}
.icons{display:flex;flex-wrap:wrap;gap:14px;padding:12px}
.icons figure{margin:0;text-align:center;width:72px}
.icons figure span{display:inline-block;padding:0 3px;margin-top:3px}
.alert{display:flex;gap:14px}
.alert img{flex:0 0 auto}
.parts{background:#fff;color:#000;padding:16px 24px 40px;font-family:Geneva,Verdana,sans-serif}
.parts h2{font:bold 18px Charcoal,Chicago,Geneva,sans-serif;border-bottom:2px solid #000;margin:28px 0 10px}
.grid{display:flex;flex-wrap:wrap;gap:14px;align-items:flex-end}
.grid figure{margin:0;display:flex;flex-direction:column;align-items:center;max-width:280px}
.grid figure .pic{background:repeating-conic-gradient(#ddd 0 25%,#fff 0 50%) 0 0/12px 12px;padding:4px;display:flex;align-items:center;justify-content:center}
.grid figure img{image-rendering:pixelated}
.grid figcaption{font-size:10px;color:#333;text-align:center;margin-top:3px}
.grid figcaption.unused{color:#a33}
.swatches{display:flex;flex-wrap:wrap;gap:6px}
.swatches span{display:inline-flex;flex-direction:column;align-items:center;font-size:10px;width:64px}
.swatches i{display:block;width:40px;height:22px;border:1px solid #000}
.kinds{display:flex;flex-wrap:wrap;gap:24px;align-items:flex-start}
.kinds .win{margin-bottom:4px}
.kinds figure{margin:0}
.kinds figcaption{font-size:11px;margin-top:4px}
.choose label{display:inline-flex;align-items:center;gap:4px;margin:2px 10px 2px 0}
.note{font-size:11px;color:#444}
.about{display:flex;gap:16px;align-items:flex-start}
.about pre{font:11px Geneva,Verdana,sans-serif;white-space:pre-wrap;margin:0;max-width:340px}
.strip{display:flex;align-items:center;gap:6px;margin:6px 0}
.bar-demo{display:block;box-sizing:border-box}
'''


def fig(src, cap, used=True, scale=1, w=None, h=None):
    st = ''
    if scale != 1 and w: st = ' style="width:%dpx;height:%dpx"' % (w * scale, h * scale)
    return ('<figure><div class="pic"><img src="%s" alt=""%s></div><figcaption%s>%s</figcaption></figure>'
            % (src, st, '' if used else ' class="unused"', cap))


def appearance_window(p, hl):
    S = p.S; parts = []
    g = 'name="hl"'
    if hl:
        opts = '<label class="rb"><input type="radio" %s checked><i></i>Scheme default</label>' % g
        opts += ''.join('<label class="rb"><input type="radio" %s id="hl%d"><i></i>%s</label>' % (g, j, c) for j, i, c in hl)
        parts.append('<h3>Highlight colour (menus)</h3><div class="choose">%s</div>' % opts)
    pv = [(j, COLOURS[j]) for j in range(8) if S.cicn(-10223 + j)] + \
         [(8 + j, c) for j, c in enumerate(['Olive', 'Plum', 'Rose', 'Teal']) if S.cicn(-10074 + j)]
    if pv:
        opts = '<label class="rb"><input type="radio" name="pc" checked><i></i>Scheme default</label>'
        opts += ''.join('<label class="rb"><input type="radio" name="pc" id="pc%d"><i></i>%s</label>' % (j, c) for j, c in pv)
        parts.append('<h3>Progress bar colour</h3><div class="choose">%s</div>' % opts)
    tv = [(j, c) for j, c in enumerate(COLOURS2) if S.cicn(-9472 + 4 * j)]
    if tv:
        opts = '<label class="rb"><input type="radio" name="th" checked><i></i>Scheme default</label>'
        opts += ''.join('<label class="rb"><input type="radio" name="th" id="th%d"><i></i>%s</label>' % (j, c) for j, c in tv)
        parts.append('<h3>Scroll bar thumb colour</h3><div class="choose">%s</div>' % opts)
    if not parts: return ''
    parts.append('<p class="note">The choices change the menus, progress bars and scroll bars on this page.</p>')
    return p.window('doc', 'Appearance', ''.join(parts), style='width:330px')


def about_window(p):
    S = p.S; body = []
    for i in (-14320, -14301, -14336):
        if S.has('PICT', i) and S.img('PICT', i):
            body.append('<img src="%s" alt="">' % S.u('PICT', i)); break
    text = []
    for (t, i), (n, d) in sorted(S.res.items()):
        try:
            if t == 'vers' and len(d) > 7:
                ln = d[6]; short = d[7:7 + ln].decode('mac_roman'); q = 7 + ln
                long_ = d[q + 1:q + 1 + d[q]].decode('mac_roman') if q < len(d) else ''
                text.append('Version %s  %s' % (short, long_))
            elif t == 'STR#' and i in (-14320, -14336):
                n2 = struct.unpack_from('>H', d, 0)[0]; q = 2
                for _ in range(n2):
                    text.append(d[q + 1:q + 1 + d[q]].decode('mac_roman')); q += 1 + d[q]
            elif t == 'STR ' and len(d):
                text.append(d[1:1 + d[0]].decode('mac_roman'))
            elif t == 'TEXT':
                text.append(d.decode('mac_roman').replace('\r', '\n'))
        except (IndexError, struct.error):
            pass
    sounds = []
    for (t, i), (n, d) in sorted(S.res.items()):
        if t == 'snd ':
            w = snd_wav(d)
            if w:
                fn = 'img/snd%d.wav' % (i & 0xFFFF)
                open(os.path.join(S.out, fn), 'wb').write(w)
                sounds.append('<div>%s<br><audio controls src="%s"></audio></div>' % (esc(n or 'Sound %d' % i), fn))
    txt = '<pre>%s</pre>' % esc('\n'.join(x for x in text if x.strip())[:3000]) if text else ''
    if not body and not txt and not sounds: return ''
    return p.window('mm', 'About %s' % p.title, '<div class="about">%s<div>%s%s</div></div>' % (
        ''.join(body), txt, ''.join(sounds)), style='width:560px')


def gallery(p):
    """every window kind, every control state, every picture"""
    S = p.S; out = ['<section class="parts"><h1>%s: every part</h1>'
                    '<p class="note">Everything the scheme contains. Captions in red are parts the page above '
                    'has no use for (or that this script does not know).</p>' % esc(p.title)]
    # windows, active and inactive
    ks = []
    for key, label, wid, ac, ic, grow, pr in KINDS:
        if not (S.cicn(ac) or S.cicn(ic)): continue
        k = p.kind(key)
        if not k or k.get('old'): continue
        for force, st in (('force-a', 'active'), ('force-i', 'inactive')):
            body = '' if key.endswith('col') else '<div style="width:120px;height:40px"></div>'
            ks.append('<figure>%s<figcaption>%s, %s</figcaption></figure>' % (
                p.window(key, 'Untitled', body, cls=force, style='width:%dpx' % max(k['W'] + 60, 180)), label, st))
    if not ks and S.cicn(-14331):
        for key, label, *_ in OLD_KINDS:
            for force, st in (('force-a', 'active'), ('force-i', 'inactive')):
                ks.append('<figure>%s<figcaption>%s, %s (1.x)</figcaption></figure>' % (
                    p.window(key, 'Untitled', '<div style="width:140px;height:40px"></div>', cls=force), label, st))
    if ks: out.append('<h2>Windows</h2><div class="kinds">%s</div>' % ''.join(ks))
    # 9-slice parts shown stretched
    demo = []
    for i in sorted(NAMES):
        im = S.part(i)[0]
        if im is None or i > -8190 or i < -10240: continue
        nm = NAMES[i]
        if any(w in nm for w in ('thumbs', 'triangle', 'little arrows', 'arrow part', 'arrow only',
                                 'popup arrow', 'tick', 'checkbox', 'radio')): continue
        vert = 'vertical' in nm or 'pointing right' in nm or 'pointing left' in nm
        bar = any(w in nm for w in ('scroll bar', 'track', 'header', 'progress', 'ghost', 'thumb'))
        w, h = (im.w, max(im.h, 150)) if vert else (max(im.w * 2, 150), im.h if bar else max(im.h, 24))
        demo.append('<figure><div class="bar-demo" style="width:%dpx;height:%dpx;box-sizing:border-box;%s"></div>'
                    '<figcaption>%s<br>%d, stretched</figcaption></figure>' % (w, h, S.nine(i), esc(nm), i))
    if demo: out.append('<h2>Stretched parts</h2><div class="grid">%s</div>' % ''.join(demo))
    # every picture
    for t, title in (('cicn', 'Colour icons (cicn)'), ('ppat', 'Patterns (ppat)'), ('PICT', 'Pictures (PICT)'),
                     ('icns', 'Icons (icns)'), ('icl8', 'Icons (icl8)'), ('ICN#', 'Icons (ICN#)'),
                     ('ics8', 'Small icons (ics8)'), ('crsr', 'Cursors (crsr)'), ('PAT ', 'Patterns (PAT)')):
        items = []
        for (tt, i) in sorted(k for k in S.res if k[0] == t):
            im = S.img(t, i)
            if im is None: continue
            used = (t, i) in S.used
            src = S.url(im, '%s%d' % (t, i))
            w, h = (im.w, im.h) if isinstance(im, Img) else (32, 32)
            sc = 2 if max(w, h) <= 48 else 1
            nm = S.name(t, i) or ''
            cap = '%s %d<br>%s%s<br>%d×%d' % (t, i, esc(NAMES.get(i, '') if t in ('cicn', 'ppat') else ''),
                                             ('<br><i>%s</i>' % esc(nm)) if nm else '', w, h)
            extra = ''
            if t == 'crsr':
                img, hx, hy = crsr(S.data('crsr', i))
                extra = ' style="cursor:url(%s) %d %d,auto"' % (S.url(img, 'crsr'), hx, hy)
                items.append('<figure><div class="pic"%s><img src="%s" alt="" style="width:32px;height:32px"></div>'
                             '<figcaption>%s<br>(point here)</figcaption></figure>' % (extra, src, cap))
                continue
            items.append(fig(src, cap, used or t not in ('cicn', 'ppat'), sc, w, h))
        if items: out.append('<h2>%s</h2><div class="grid">%s</div>' % (title, ''.join(items)))
    # colour tables
    cts = []
    for t in ('clut', 'wctb', 'dctb', 'actb', 'cctb', 'mctb', 'fctb', 'pltt'):
        for (tt, i) in sorted(k for k in S.res if k[0] == t):
            try: rows = colour_table(S.data(t, i))
            except struct.error: continue
            if not rows: continue
            names = WCTB_PARTS if t in ('wctb', 'dctb', 'actb') else CCTB_PARTS if t == 'cctb' else {}
            sw = ''.join('<span><i style="background:%s"></i>%s<br>%s</span>' % (
                hexc(c), esc(names.get(v, v) if names else v), hexc(c)) for v, c in rows[:256])
            nm = S.name(t, i)
            cts.append('<h3>%s %d%s</h3><div class="swatches">%s</div>' % (t, i, ' “%s”' % esc(nm) if nm else '', sw))
    if cts: out.append('<h2>Colour tables</h2>%s' % ''.join(cts))
    # what else is in there
    from collections import Counter
    c = Counter(t for t, i in S.res)
    out.append('<h2>Resources</h2><p class="note">%s</p>' % esc(', '.join('%s × %d' % kv for kv in sorted(c.items()))))
    out.append('</section>')
    return ''.join(out)


def build(S, title, out):
    p = Page(S, title)
    p.add(BASE_CSS)
    # desktop
    desk = ''
    if S.has('ppat', 17): desk = 'body{background:url(%s)}' % S.u('ppat', 17)
    elif S.has('PAT ', 16): desk = 'body{background:url(%s)}' % S.u('PAT ', 16)
    p.add(desk)
    if S.has('crsr', 0):
        img, hx, hy = crsr(S.data('crsr', 0)); S.used.add(('crsr', 0))
        p.add('body{cursor:url(%s) %d %d,auto}' % (S.url(img, 'crsr'), hx, hy))
    hl = ctl_menu_css(p)
    ctl_disclosure_css(p)
    ctl_scroll_css(p)
    # dialog and alert backgrounds
    for key, a, i in (('dlg', -9776, -9775), ('mm', -9776, -9775), ('alert', -9774, -9773), ('malert', -9774, -9773)):
        b = S.bg(a)
        if b:
            p.add('.k-%s .wc{%s}' % (key, b))
            bi = S.bg(i)
            if bi: p.add('%s{%s}' % (INACT('&.k-%s .wc' % key), bi))
    nb = S.bg(-9552)
    if nb: p.add('.icons figure span{%s}' % nb)
    ib = S.bg(-9551)
    if ib: p.add('.icons{%s}' % ib)

    wins = []
    bev = ctl_bevels(p); pops = ctl_popups(p) + ctl_little_arrows(p)
    controls = (ctl_buttons(p) + ctl_checks(p) + ('<h3>Bevel buttons</h3>' + bev if bev else '') +
                ('<h3>Popup menus and little arrows</h3>' + pops if pops else ''))
    if not controls: controls = '<p>This scheme has no control pictures; the Mac would draw its own.</p>'
    wins.append(p.window('doc', 'Controls', controls, cls='front', style='width:520px'))
    sl = ctl_sliders(p); pg = ctl_progress(p)
    if sl or pg:
        wins.append(p.window('doc', 'Sliders and Progress', sl + ('<h3>Progress</h3>' + pg if pg else ''), style='width:400px'))
    text = ''.join('<p>%s</p>' % t for t in [
        'Scroll this text with the scheme’s own scroll bars: the arrows press, the thumb drags, the track '
        'pages. Click another window and these turn into the inactive ones.'] + [
        'Line %d. Kaleidoscope drew every part of the Mac OS interface from pictures like these.' % n for n in range(1, 30)])
    sc = '<div class="sc scroll-text" style="height:180px">%s</div>' % text
    extra = []
    if S.cicn(-8274): extra.append('<h3>Double arrows</h3><div class="sc2 scroll-text" style="height:110px">%s</div>' % text)
    if S.cicn(-8260): extra.append('<h3>Small</h3><div class="sc-small scroll-text" style="height:110px">%s</div>' % text)
    wins.append(p.window('doc', 'Scrolling', sc + ''.join(extra) + '<p class="note">Drag the corner to resize.</p>',
                         style='width:340px;resize:both;overflow:hidden'))
    lst = ctl_list(p)
    plac = ctl_placard(p)
    wins.append(p.window('doc', 'Macintosh HD', lst + ('<div style="margin-top:6px">%s</div>' % plac if plac else ''),
                         style='width:560px', wc_cls='flush'))
    tabs = ctl_tabs(p)
    if tabs: wins.append(p.window('mm', 'Tabs', tabs, style='width:380px'))
    # alert with the alert icons
    aicons = [i for i in (0, 1, 2) if S.cicn(i)] or [i for i in (3000, 3001, 3002) if S.cicn(i)]
    ai = ''.join('<img src="%s" alt="">' % S.u('cicn', i) for i in aicons[:1])
    wins.append(p.window('malert', 'Alert', '<div class="alert">%s<div><b>The scheme could not be applied.</b><br>'
                         'This is an alert, with the scheme’s alert icon and background.<div class="row" style="justify-content:flex-end">'
                         '%s</div></div></div>' % (ai, '<button class="pb">Cancel</button><span class="ring"><button class="pb">OK</button></span>'
                                                  if S.cicn(-10231) else '<button class="pb">OK</button>'), style='width:360px'))
    if len(aicons) > 1:
        wins.append(p.window('dlg', 'Dialog', '<div class="row" style="gap:16px">%s</div><p>A dialog with the dialog background.</p>' % ''.join(
            '<img src="%s" alt="">' % S.u('cicn', i) for i in aicons), style='width:300px'))
    # icons on the desktop background
    pics = [i for i in range(-4000, -3968) if S.cicn(i)]
    icns_ = [i for (t, i) in S.res if t == 'icns'][:12]
    figs = ''.join('<figure><img src="%s" alt="" style="width:32px;height:32px"><br><span>%s</span></figure>' % (
        S.u('icns', i), esc(S.name('icns', i) or 'Icon')) for i in icns_ if S.img('icns', i))
    figs += ''.join('<figure><img src="%s" alt="" style="width:32px"><br><span>%s</span></figure>' % (
        S.u('cicn', i), esc(S.name('cicn', i) or NAMES.get(i, ''))) for i in pics[:8])
    if figs: wins.append(p.window('util', 'Icons', '<div class="icons">%s</div>' % figs, style='width:420px', wc_cls='flush'))
    for key, title in (('side', ''), ('tless', ''), ('popup', 'Popup')):
        k = p.kind(key)
        if k and not k.get('old'):
            wins.append(p.window(key, title, '<div style="width:110px;height:60px;padding:4px">%s</div>' % (
                {'side': 'Side utility', 'tless': 'Utility without title', 'popup': 'Popup window'}[key])))
    ap = appearance_window(p, hl)
    if ap: wins.append(ap)
    ab = about_window(p)
    if ab: wins.append(ab)
    page = ('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" '
            'content="width=device-width"><title>%s</title><link rel="stylesheet" href="style.css"></head><body>'
            '%s<main class="desk">%s</main>%s</body></html>' % (
                esc(title), menubar_html(p, hl), ''.join(wins), gallery(p)))
    with open(os.path.join(out, 'index.html'), 'w', encoding='utf-8') as f: f.write(page)
    with open(os.path.join(out, 'style.css'), 'w', encoding='utf-8') as f: f.write('\n'.join(x for x in p.css if x))


def main():
    ap = argparse.ArgumentParser(description='Turn a Kaleidoscope scheme into an HTML/CSS/PNG page (no JavaScript).')
    ap.add_argument('scheme', nargs='+', help='.sit, .hqx, .bin, a scheme file, or its resource fork')
    ap.add_argument('-o', '--out', help='folder for the page (default: next to the scheme, named after it)')
    ap.add_argument('--open', action='store_true', help='open the page in the browser when done')
    a = ap.parse_args()
    made = []
    for path in a.scheme:
        try:
            schemes = find_schemes(path)
        except Exception as e:
            print('%s: %s' % (path, e), file=sys.stderr); continue
        if not schemes:
            print('%s: no Kaleidoscope scheme found in it' % path, file=sys.stderr); continue
        for name, rsrc in schemes:
            safe = re.sub(r'[/:\\\x00-\x1f]+', '_', name).strip() or 'scheme'
            if a.out:
                out = a.out if len(schemes) == 1 and len(a.scheme) == 1 else os.path.join(a.out, safe)
            else:
                out = os.path.join(os.path.dirname(os.path.abspath(path)), safe)
            os.makedirs(out, exist_ok=True)
            S = Scheme(parse_rsrc(rsrc), out)
            build(S, name, out)
            print('%s -> %s' % (name, os.path.join(out, 'index.html')))
            made.append(os.path.join(out, 'index.html'))
    if a.open and made:
        import webbrowser
        for m in made: webbrowser.open('file://' + os.path.abspath(m))
    return 0 if made else 1


if __name__ == '__main__':
    sys.exit(main())
