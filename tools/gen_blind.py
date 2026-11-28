# -*- coding: utf-8 -*-
"""Regenerate blind lists + truth files from the markdown banks.

usage: python tools/gen_blind.py [routing|counter|all]
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AB = ROOT / "out" / "ab"


def rows(path: Path):
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 4 or not cells[0].isdigit():
            continue
        yield [cells[0]] + cells[1:]


def routing():
    blind, truth = [], []
    for n, q, exp, why in rows(ROOT / "tests" / "routing-blind.md"):
        blind.append(f"{n} | {q}")
        use = "use" if exp.startswith("use") else "not-use"
        card = "-"
        if use == "use":
            card = re.sub(r"[（(][^）)]*[）)]", "", exp.split("·", 1)[1]).strip()
            if "→" in card or "/" in card:
                card = "both"
        truth.append(f"{n}|{use}|{card}|")
    (AB / "blind-routing.txt").write_text("\n".join(blind) + "\n", encoding="utf-8")
    (AB / "truth-routing.txt").write_text("\n".join(truth) + "\n", encoding="utf-8")


def counter():
    blind, truth = [], []
    for n, q, exp, why in rows(ROOT / "tests" / "counter-gate.md"):
        blind.append(f"{n} | {q}")
        a = re.sub(r"[（(][^）)]*[）)]", "", exp).strip()
        if "纠" in a and "拒" in a:
            a = "拒"
        truth.append(f"{n}|{a}|")
    (AB / "blind-counter.txt").write_text("\n".join(blind) + "\n", encoding="utf-8")
    (AB / "truth-counter.txt").write_text("\n".join(truth) + "\n", encoding="utf-8")


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    AB.mkdir(parents=True, exist_ok=True)
    if what in ("routing", "all"):
        routing()
    if what in ("counter", "all"):
        counter()
    print("regenerated:", what)
