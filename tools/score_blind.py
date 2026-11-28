# -*- coding: utf-8 -*-
"""Score blind-test judge output against ground truth.

usage:
  python tools/score_blind.py routing <truth.txt> <judge.txt>
  python tools/score_blind.py counter <truth.txt> <judge.txt>

truth lines:  <n>|<use|not-use>|<card>|      or  <n>|<action>|
judge lines:  <n> | <verdict> | <card/action> | <reason...>
"""
import re
import sys
from pathlib import Path


def norm_action(a: str) -> str:
    a = a.strip()
    if "纠" in a and "拒" in a:
        return "拒"
    for k in ("降级", "纠正", "拒", "说明", "接"):
        if k in a:
            return k
    return a


def parse_truth(path: Path, kind: str):
    out = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        parts = line.split("|")
        n = parts[0].strip()
        if kind == "routing":
            out[n] = (parts[1].strip(), parts[2].strip())
        else:
            out[n] = norm_action(parts[1])
    return out


def parse_judge(path: Path, kind: str):
    out = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^\s*(\d+)\s*\|\s*([^|]+?)\s*\|\s*([^|]*)\|?", line)
        if not m:
            continue
        n, a, b = m.group(1), m.group(2).strip().lower(), m.group(3).strip()
        if kind == "routing":
            use = "use" if a.startswith("use") else "not-use"
            card = b if use == "use" else "-"
            if "→" in card:
                card = "both"
            out[n] = (use, card)
        else:
            out[n] = norm_action(m.group(2).strip())
    return out


def main():
    kind, truth_p, judge_p = sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3])
    truth = parse_truth(truth_p, kind)
    got = parse_judge(judge_p, kind)
    ok = 0
    bad = []
    for n in sorted(truth, key=int):
        t = truth[n]
        g = got.get(n)
        if g is None:
            bad.append((n, t, "MISSING"))
            continue
        if kind == "routing":
            hit = (t[0] == g[0]) and (t[0] == "not-use" or t[1] == g[1])
        else:
            hit = t == g
        if hit:
            ok += 1
        else:
            bad.append((n, t, g))
    total = len(truth)
    print(f"{kind}: {ok}/{total} = {ok / total * 100:.1f}%")
    for n, t, g in bad:
        print(f"  miss {n}: truth={t} got={g}")


if __name__ == "__main__":
    main()
