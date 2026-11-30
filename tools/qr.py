"""A small QR code maker, standard library only, so nothing has to be installed.

Written Nov 30 2026 for the gym screen ads. Byte mode, error correction level M, the smallest version from 1 to 6 that
fits the text, one block of error correction codewords for those versions at level M except where the table says two.
It follows the public QR specification, ISO 18004, the same steps as Project Nayuki's reference generator.

    from qr import make
    rows = make("https://www.velacorehealth.com/gym")   # list of lists of booleans, True is dark, no quiet zone

Check every code it makes by scanning it with a phone before it is printed or sent anywhere.
"""

# version: (total codewords, ec codewords per block, number of blocks) at level M
_M = {1: (26, 10, 1), 2: (44, 16, 1), 3: (70, 26, 1), 4: (100, 18, 2), 5: (134, 24, 2), 6: (172, 16, 4)}
_ALIGN = {1: [], 2: [6, 18], 3: [6, 22], 4: [6, 26], 5: [6, 30], 6: [6, 34]}


def _gf_mul(x, y):
    z = 0
    for i in range(7, -1, -1):
        z = (z << 1) ^ ((z >> 7) * 0x11D)
        z ^= ((y >> i) & 1) * x
    return z


def _rs_divisor(degree):
    result = [0] * (degree - 1) + [1]
    root = 1
    for _ in range(degree):
        for j in range(degree):
            result[j] = _gf_mul(result[j], root)
            if j + 1 < degree:
                result[j] ^= result[j + 1]
        root = _gf_mul(root, 2)
    return result


def _rs_remainder(data, divisor):
    result = [0] * len(divisor)
    for b in data:
        factor = b ^ result.pop(0)
        result.append(0)
        for i, coef in enumerate(divisor):
            result[i] ^= _gf_mul(coef, factor)
    return result


def _codewords(text):
    raw = text.encode("utf-8")
    for version in sorted(_M):
        total, ecc, blocks = _M[version]
        data_len = total - ecc * blocks
        if 4 + 8 + 8 * len(raw) <= data_len * 8:
            break
    else:
        raise ValueError("text too long for versions 1 to 6")
    bits = [0, 1, 0, 0] + [(len(raw) >> i) & 1 for i in range(7, -1, -1)]
    for b in raw:
        bits += [(b >> i) & 1 for i in range(7, -1, -1)]
    bits += [0] * min(4, data_len * 8 - len(bits))
    bits += [0] * (-len(bits) % 8)
    data = [int("".join(map(str, bits[i:i + 8])), 2) for i in range(0, len(bits), 8)]
    pad = 0xEC
    while len(data) < data_len:
        data.append(pad)
        pad ^= 0xEC ^ 0x11
    # split into blocks; at level M for versions 1 to 6 every block has the same length
    size = data_len // blocks
    div = _rs_divisor(ecc)
    dblocks = [data[i * size:(i + 1) * size] for i in range(blocks)]
    eblocks = [_rs_remainder(b, div) for b in dblocks]
    out = [b[i] for i in range(size) for b in dblocks] + [b[i] for i in range(ecc) for b in eblocks]
    return version, out


class _Grid:
    def __init__(self, version):
        self.n = 17 + 4 * version
        self.m = [[False] * self.n for _ in range(self.n)]
        self.f = [[False] * self.n for _ in range(self.n)]

    def set_f(self, x, y, dark):
        self.m[y][x] = dark
        self.f[y][x] = True


def _format_bits(g, mask):
    data = (0 << 3) | mask  # level M is 00
    rem = data
    for _ in range(10):
        rem = (rem << 1) ^ ((rem >> 9) * 0x537)
    bits = ((data << 10) | rem) ^ 0x5412
    bit = lambda i: (bits >> i) & 1 == 1
    n = g.n
    for i in range(6):
        g.set_f(8, i, bit(i))
    g.set_f(8, 7, bit(6))
    g.set_f(8, 8, bit(7))
    g.set_f(7, 8, bit(8))
    for i in range(9, 15):
        g.set_f(14 - i, 8, bit(i))
    for i in range(8):
        g.set_f(n - 1 - i, 8, bit(i))
    for i in range(8, 15):
        g.set_f(8, n - 15 + i, bit(i))
    g.set_f(8, n - 8, True)


def _function_patterns(g, version):
    n = g.n
    for i in range(n):
        g.set_f(6, i, i % 2 == 0)
        g.set_f(i, 6, i % 2 == 0)
    for cx, cy in ((3, 3), (n - 4, 3), (3, n - 4)):
        for dy in range(-4, 5):
            for dx in range(-4, 5):
                x, y = cx + dx, cy + dy
                if 0 <= x < n and 0 <= y < n:
                    g.set_f(x, y, max(abs(dx), abs(dy)) not in (2, 4))
    pos = _ALIGN[version]
    last = len(pos) - 1
    for i, ax in enumerate(pos):
        for j, ay in enumerate(pos):
            if (i == 0 and j == 0) or (i == 0 and j == last) or (i == last and j == 0):
                continue
            for dy in range(-2, 3):
                for dx in range(-2, 3):
                    g.set_f(ax + dx, ay + dy, max(abs(dx), abs(dy)) != 1)
    _format_bits(g, 0)


def _place(g, data):
    n, i = g.n, 0
    right = n - 1
    while right >= 1:
        if right == 6:
            right = 5
        for vert in range(n):
            for j in range(2):
                x = right - j
                upward = (right + 1) & 2 == 0
                y = n - 1 - vert if upward else vert
                if not g.f[y][x] and i < len(data) * 8:
                    g.m[y][x] = (data[i >> 3] >> (7 - (i & 7))) & 1 == 1
                    i += 1
        right -= 2


_MASKS = [lambda x, y: (x + y) % 2 == 0, lambda x, y: y % 2 == 0, lambda x, y: x % 3 == 0,
          lambda x, y: (x + y) % 3 == 0, lambda x, y: (x // 3 + y // 2) % 2 == 0,
          lambda x, y: x * y % 2 + x * y % 3 == 0, lambda x, y: (x * y % 2 + x * y % 3) % 2 == 0,
          lambda x, y: ((x + y) % 2 + x * y % 3) % 2 == 0]


def _apply_mask(g, k):
    for y in range(g.n):
        for x in range(g.n):
            if not g.f[y][x] and _MASKS[k](x, y):
                g.m[y][x] = not g.m[y][x]


def _penalty(m):
    n, p = len(m), 0
    lines = [row for row in m] + [[m[y][x] for y in range(n)] for x in range(n)]
    for line in lines:
        run, prev = 0, None
        for v in line:
            run = run + 1 if v == prev else 1
            prev = v
            if run == 5:
                p += 3
            elif run > 5:
                p += 1
        s = "".join("1" if v else "0" for v in line)
        p += 40 * (s.count("10111010000") + s.count("00001011101"))
    for y in range(n - 1):
        for x in range(n - 1):
            if m[y][x] == m[y][x + 1] == m[y + 1][x] == m[y + 1][x + 1]:
                p += 3
    dark = sum(v for row in m for v in row)
    p += 10 * (abs(dark * 20 - n * n * 10) // (n * n))
    return p


def make(text):
    version, data = _codewords(text)
    best = None
    for k in range(8):
        g = _Grid(version)
        _function_patterns(g, version)
        _place(g, data)
        _apply_mask(g, k)
        _format_bits(g, k)
        score = _penalty(g.m)
        if best is None or score < best[0]:
            best = (score, k, [row[:] for row in g.m])
    return best[2]


def svg(text, module=10, quiet=4, dark="#15302A", light="#FFFFFF"):
    """The code as an SVG string, with the 4 module quiet zone the specification asks for."""
    rows = make(text)
    n = len(rows) + 2 * quiet
    path = "".join(f"M{x + quiet},{y + quiet}h1v1h-1z" for y, row in enumerate(rows) for x, v in enumerate(row) if v)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {n} {n}" width="{n * module}" height="{n * module}" '
            f'shape-rendering="crispEdges"><rect width="{n}" height="{n}" fill="{light}"/><path d="{path}" fill="{dark}"/></svg>')
