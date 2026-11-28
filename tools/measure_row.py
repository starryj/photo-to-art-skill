import json,sys,os
for p in sys.argv[1:]:
    d=json.load(open(p,encoding="utf-8"))
    name=os.path.basename(os.path.dirname(p))
    t=d["tone"]; hu=d["hue_families"]; ml=d["main_horizontal_line"]; dm=d["dark_masses"]; bp=d["bright_pools"]
    sc=d["subject_candidates"]["list"]
    print(f"[{name}] px={d['image']['px']} tone p5={t['L_p5']:.1f} med={t['L_median']:.1f} p99={t['L_p99']:.1f} span={t['span_ratio']:.2f} | hue blue={hu['blue']:.1f} neutral={hu['neutral']:.1f} warm={hu['warm']:.1f} other={hu['other']:.1f} | hline y={ml['y']:.3f} near={ml['nearest']} band={ml['band']} | dark={dm['area_frac']:.3f} bright={bp['area_frac']:.3f} | subj={len(sc)}")
    for s in sc[:3]:
        print("   subj:", {k:s[k] for k in list(s)[:6]})
