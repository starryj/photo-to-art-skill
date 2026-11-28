import json, subprocess, sys, pathlib
root = pathlib.Path(r"G:\AI_Workspace\04-MadeMySkills\photo-to-art")
meas = pathlib.Path(r"G:\AI_Workspace\04-MadeMySkills\photo-vision\tools\measure_photo.py")
styles = ["mono","ink","wc","pen","oil","pencil","cel","wood"]
rows = []
for s in styles:
    img = root / "out" / "exp" / f"dsc-3671-{s}-jimeng-1.png"
    if not img.exists():
        print(f"{s}\tMISSING"); continue
    out = root / "out" / "analysis" / f"m3671-{s}"
    out.mkdir(parents=True, exist_ok=True)
    subprocess.run([sys.executable, str(meas), str(img), "--out", str(out), "--max-side", "1400"],
                   check=False, capture_output=True, text=True)
    d = json.loads((out / "measure.json").read_text(encoding="utf-8"))
    tone = d["tone"]; hue = d["hue_families"]
    print(f"{s}\tL_p5={tone['L_p5']}\tmed={tone['L_median']}\tp99={tone['L_p99']}\tspan={tone['span_ratio']}"
          f"\tblue={hue['blue']:.3f}\tneutral={hue['neutral']:.3f}\twarm={hue['warm']:.3f}")
