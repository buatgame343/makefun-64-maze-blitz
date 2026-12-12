import sys, os, glob

def solve(data):
    lines = data.splitlines()
    if not lines:
        return ''
    idx = 0
    while idx < len(lines) and not lines[idx].strip():
        idx += 1
    if idx >= len(lines):
        return ''
    t = int(lines[idx].split()[0]); idx += 1
    out = []
    for _ in range(t):
        while idx < len(lines) and not lines[idx].strip():
            idx += 1
        if idx >= len(lines):
            break
        r, c = map(int, lines[idx].split()[:2]); idx += 1
        rows = []
        for i in range(r):
            row = lines[idx] if idx < len(lines) else b''
            idx += 1
            if len(row) < c:
                row = row + b'#' * (c - len(row))
            rows.append(row[:c])
        grid = b''.join(rows)
        s = grid.find(b'S'); e = grid.find(b'E')
        if s < 0 or e < 0:
            out.append('-1'); continue
        dist = [-1] * (r * c)
        dist[s] = 0
        q = [s]; head = 0
        while head < len(q):
            u = q[head]; head += 1
            if u == e:
                break
            d = dist[u] + 1
            x = u % c
            if x and dist[u-1] < 0 and grid[u-1] != 35:
                dist[u-1] = d; q.append(u-1)
            if x + 1 < c and dist[u+1] < 0 and grid[u+1] != 35:
                dist[u+1] = d; q.append(u+1)
            if u >= c and dist[u-c] < 0 and grid[u-c] != 35:
                dist[u-c] = d; q.append(u-c)
            if u + c < r * c and dist[u+c] < 0 and grid[u+c] != 35:
                dist[u+c] = d; q.append(u+c)
        out.append(str(dist[e]))
    return '\n'.join(out) + ('\n' if out else '')

def main():
    a = sys.argv[1:]
    if len(a) >= 2:
        with open(a[0], 'rb') as f: data = f.read()
        with open(a[1], 'w') as f: f.write(solve(data))
    elif len(a) == 1 and os.path.isfile(a[0]):
        with open(a[0], 'rb') as f: sys.stdout.write(solve(f.read()))
    elif os.path.isdir('/input'):
        os.makedirs('/output', exist_ok=True)
        for p in sorted(glob.glob('/input/*.in')):
            with open(p, 'rb') as f: data = f.read()
            name = os.path.splitext(os.path.basename(p))[0] + '.out'
            with open(os.path.join('/output', name), 'w') as f: f.write(solve(data))
    else:
        sys.stdout.write(solve(sys.stdin.buffer.read()))

if __name__ == '__main__':
    main()
