# Maze Blitz solver: bit-parallel BFS over a big-int bitmask.
from os import listdir

# '.'(46), 'E'(69), 'S'(83) -> '1'; everything else -> '0'
TAB1 = b'0' * 46 + b'1' + b'0' * 22 + b'1' + b'0' * 13 + b'1' + b'0' * 172
# newline -> '#', identity otherwise
TABW = bytes(range(10)) + b'#' + bytes(range(11, 256))


def cell_bfs(data, gs, gl, C, start, target_byte):
    """Plain BFS over a padded bytearray; visited cells become walls."""
    stride = C + 1
    pad = b'#' * stride
    g = bytearray(pad + data[gs:gs + gl].translate(TABW) + pad)
    s = start + stride
    g[s] = 35
    q = [s]
    ap = q.append
    head = 0
    level = 1
    d = 0
    while head < level:
        d += 1
        while head < level:
            p = q[head]
            head += 1
            x = p - 1
            v = g[x]
            if v != 35:
                if v == target_byte:
                    return d
                g[x] = 35
                ap(x)
            x = p + 1
            v = g[x]
            if v != 35:
                if v == target_byte:
                    return d
                g[x] = 35
                ap(x)
            x = p - stride
            v = g[x]
            if v != 35:
                if v == target_byte:
                    return d
                g[x] = 35
                ap(x)
            x = p + stride
            v = g[x]
            if v != 35:
                if v == target_byte:
                    return d
                g[x] = 35
                ap(x)
        level = len(q)
    return -1


name = listdir('/input')[0]
with open('/input/' + name, 'rb') as fh:
    data = fh.read()

nl = data.index(b'\n')
T = int(data[:nl])
pos = nl + 1
# One C-speed pass: open cells become '1', walls/newlines/headers '0',
# so each maze parses into a bitmask with int(..., 2).  The newline at
# each row end is a 0 bit, which also blocks left/right wrap-around.
tr = data.translate(TAB1)
ans = []
ap = ans.append

for _ in range(T):
    sp = data.index(b' ', pos)
    nl = data.index(b'\n', sp)
    R = int(data[pos:sp])
    C = int(data[sp + 1:nl])
    gs = nl + 1
    stride = C + 1
    gl = R * stride
    s = data.index(b'S', gs) - gs
    e = data.index(b'E', gs) - gs
    pos = gs + gl
    openm = int(tr[gs:gs + gl], 2)
    bit_s = 1 << (gl - 1 - s)
    bit_e = 1 << (gl - 1 - e)
    fa = bit_s
    fb = bit_e
    rema = openm ^ fa
    remb = openm ^ fb
    da = db = 0
    res = None
    if R * C >= 900:
        # Probe both ends for 6 layers.  Whichever frontier is smaller
        # is the better BFS root: a walled-in pocket exhausts at once,
        # and for reachable mazes the layer count is the distance from
        # either end, so the probe layers are never wasted on the
        # chosen side.
        for _ in range(6):
            da += 1
            fa = ((fa << 1) | (fa >> 1) | (fa << stride) | (fa >> stride)) & rema
            if fa & bit_e:
                res = da
                break
            if not fa:
                res = -1
                break
            rema ^= fa
            db += 1
            fb = ((fb << 1) | (fb >> 1) | (fb << stride) | (fb >> stride)) & remb
            if fb & bit_s:
                res = db
                break
            if not fb:
                res = -1
                break
            remb ^= fb
        if res is not None:
            ap(str(res))
            continue
        if fb.bit_count() < fa.bit_count():
            f, rem, d, target, start, tbyte = fb, remb, db, bit_s, e, 83
        else:
            f, rem, d, target, start, tbyte = fa, rema, da, bit_e, s, 69
    else:
        f, rem, d, target, start, tbyte = fa, rema, 0, bit_e, s, 69
    # Bit-parallel BFS: one layer is four shifts of a big int.
    while f:
        d += 1
        f = ((f << 1) | (f >> 1) | (f << stride) | (f >> stride)) & rem
        if f & target:
            res = d
            break
        if not f:
            res = -1
            break
        rem ^= f
        if d == 32 and f.bit_count() <= 3:
            # Corridor maze (serpentine/perfect): the frontier stays
            # tiny for thousands of layers, so per-cell BFS, whose
            # cost tracks visited cells instead of layers x grid
            # bits, is faster from here.  Restart it from the root;
            # only ~32 layers of corridor are re-walked.
            res = cell_bfs(data, gs, gl, C, start, tbyte)
            break
    else:
        res = -1
    ap(str(res))

with open('/output/' + name[:-3] + '.out', 'w') as fh:
    fh.write('\n'.join(ans) + '\n')
