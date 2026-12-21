import os
from itertools import groupby

C = [str(i).encode() for i in range(256)]


def encode(d):
    # Sample run density to pick the fastest method for this input shape.
    s = d[:2048]
    trans = sum(a != b for a, b in zip(s, s[1:]))
    span = max(1, len(s) - 1)
    if trans * 4 > span * 3:
        # Mostly single-letter runs: expand every letter to letter+'1' in C,
        # then collapse the few longer runs with one regex pass.
        import re
        tbl = {i: chr(i) + '1' for i in range(97, 123)}
        t = d.decode('ascii').translate(tbl)
        t = re.sub(r'(?P<c>.)1(?:(?P=c)1)+',
                   lambda m: m.group(1) + str(len(m.group()) // 2), t)
        return t.encode('ascii')
    if trans * 5 > span:
        # Short runs: plain byte loop into a bytearray.
        out = bytearray()
        ap = out.append
        ex = out.extend
        prev = d[0]
        n = 1
        for c in d[1:]:
            if c == prev:
                n += 1
            else:
                ap(prev)
                ex(C[n] if n < 256 else str(n).encode())
                prev = c
                n = 1
        ap(prev)
        ex(C[n] if n < 256 else str(n).encode())
        return bytes(out)
    # Long runs: groupby in C, few groups.
    L = [bytes([i]) for i in range(256)]
    out = []
    ap = out.append
    for k, g in groupby(d):
        n = len(list(g))
        ap(L[k])
        ap(C[n] if n < 256 else str(n).encode())
    return b''.join(out)


def main():
    in_dir = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), 'rb') as f:
        d = f.read().rstrip(b'\r\n')
    result = encode(d) if d else b''
    out_name = name[:-3] + '.out' if name.endswith('.in') else name + '.out'
    with open(os.path.join(out_dir, out_name), 'wb') as f:
        f.write(result + b'\n')


main()
