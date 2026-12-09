"""64-Maze Blitz solver using bidirectional level-synchronous BFS."""

import os
import sys


def _solve_maze(vis: bytearray, stride: int) -> int:
    """Return minimum 4-directional steps from 'S' (83) to 'E' (69), or -1."""
    start = vis.index(83)
    goal = vis.index(69)

    q_f = [start]
    q_b = [goal]
    me = 83
    other = 69
    dist = 0

    while q_f and q_b:
        if len(q_f) > len(q_b):
            q_f, q_b = q_b, q_f
            me, other = other, me

        nq = []
        nq_append = nq.append
        next_dist = dist + 1

        for u in q_f:
            v = u - stride
            s = vis[v]
            if s == 46:
                vis[v] = me
                nq_append(v)
            elif s == other:
                return next_dist

            v = u + stride
            s = vis[v]
            if s == 46:
                vis[v] = me
                nq_append(v)
            elif s == other:
                return next_dist

            v = u - 1
            s = vis[v]
            if s == 46:
                vis[v] = me
                nq_append(v)
            elif s == other:
                return next_dist

            v = u + 1
            s = vis[v]
            if s == 46:
                vis[v] = me
                nq_append(v)
            elif s == other:
                return next_dist

        q_f = nq
        dist = next_dist

    return -1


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
        vis = bytearray(pad + b"#" + b"#".join(tokens[idx : idx + r]) + pad)
        idx += r
        out_append(str(solve_maze(vis, stride)))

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
