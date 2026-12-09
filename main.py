"""64-Maze Blitz solver using bidirectional level-synchronous BFS."""

import os
import sys


def _solve_maze(grid: bytes, stride: int) -> int:
    """Return minimum 4-directional steps from 'S' (83) to 'E' (69), or -1."""
    start = grid.index(83)
    goal = grid.index(69)

    n = len(grid)
    dist_f = [-1] * n
    dist_b = [-1] * n
    dist_f[start] = 0
    dist_b[goal] = 0

    q_f = [start]
    q_b = [goal]
    lf = 0
    lb = 0
    inf = 10**9
    best = inf

    while q_f and q_b:
        if lf + lb >= best:
            break

        if len(q_f) <= len(q_b):
            q = q_f
            dist_me = dist_f
            dist_other = dist_b
            du = lf
            lf += 1
            expand_f = True
        else:
            q = q_b
            dist_me = dist_b
            dist_other = dist_f
            du = lb
            lb += 1
            expand_f = False

        next_d = du + 1
        nq = []
        nq_append = nq.append

        for u in q:
            v = u - stride
            if grid[v] != 35:
                do = dist_other[v]
                if do != -1:
                    cand = next_d + do
                    if cand < best:
                        best = cand
                elif dist_me[v] == -1:
                    dist_me[v] = next_d
                    nq_append(v)

            v = u + stride
            if grid[v] != 35:
                do = dist_other[v]
                if do != -1:
                    cand = next_d + do
                    if cand < best:
                        best = cand
                elif dist_me[v] == -1:
                    dist_me[v] = next_d
                    nq_append(v)

            v = u - 1
            if grid[v] != 35:
                do = dist_other[v]
                if do != -1:
                    cand = next_d + do
                    if cand < best:
                        best = cand
                elif dist_me[v] == -1:
                    dist_me[v] = next_d
                    nq_append(v)

            v = u + 1
            if grid[v] != 35:
                do = dist_other[v]
                if do != -1:
                    cand = next_d + do
                    if cand < best:
                        best = cand
                elif dist_me[v] == -1:
                    dist_me[v] = next_d
                    nq_append(v)

        if expand_f:
            q_f = nq
        else:
            q_b = nq

    return -1 if best == inf else best


def solve(data: bytes) -> str:
    """Solve a batch of mazes from raw input bytes."""
    tokens = data.split()
    if not tokens:
        return ""
    t = int(tokens[0])
    idx = 1
    out = []
    out_append = out.append
    solve_maze = _solve_maze

    for _ in range(t):
        r = int(tokens[idx])
        c = int(tokens[idx + 1])
        idx += 2
        stride = c + 1
        pad = b"#" * stride
        grid = pad + b"#" + b"#".join(tokens[idx : idx + r]) + pad
        idx += r
        out_append(str(solve_maze(grid, stride)))

    return "\n".join(out) + "\n"


def main() -> None:
    """Run batch file contract on /input -> /output, or stdin fallback."""
    input_dir = "/input"
    output_dir = "/output"
    in_files = []
    if os.path.isdir(input_dir):
        in_files = sorted(f for f in os.listdir(input_dir) if f.endswith(".in"))

    if in_files:
        os.makedirs(output_dir, exist_ok=True)
        for fname in in_files:
            in_path = os.path.join(input_dir, fname)
            out_path = os.path.join(output_dir, fname[:-3] + ".out")
            with open(in_path, "rb") as f:
                result = solve(f.read())
            with open(out_path, "w", encoding="ascii") as f:
                f.write(result)
    else:
        data = sys.stdin.buffer.read()
        if data:
            sys.stdout.write(solve(data))


if __name__ == "__main__":
    main()
