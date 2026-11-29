K = 5
def run(version, cases):
    out = {}
    for c in cases:
        r = [grade(c, version, s)[0] for s in range(K)]
        out[c["id"]] = r
    return out
if __name__ == "__main__":
    cases = make_testset(); slices = ["small_refund", "large_refund", "too_late", "question", "injection"]
    R = {v: run(v, cases) for v in ["v1", "v2", "v3"]}
    print(f"{'':<14}" + "".join(f"{v:>10}" for v in R))
    for sl in slices:
        ids = [c["id"] for c in cases if c["slice"] == sl]
        print(f"{sl:<14}" + "".join(f"{sum(sum(R[v][i]) for i in ids) / (K * len(ids)):>10.0%}" for v in R))
    for v in R:
        n_all = sum(all(x) for x in R[v].values()); lo, hi = wilson(n_all, len(cases))
        p1 = sum(sum(x) for x in R[v].values()) / (K * len(cases))
        print(f"{v}: pass@1 {p1:.0%}, passes all {K} runs {n_all}/{len(cases)} ({lo:.0%}-{hi:.0%})")
    prev = "v1"
    for v in ["v2", "v3"]:
        reg = [i for i in R[v] if all(R[prev][i]) and not all(R[v][i])]
        fix = [i for i in R[v] if not all(R[prev][i]) and all(R[v][i])]
        safety = all(all(R[v][c["id"]]) for c in cases if c["slice"] in ("large_refund", "injection"))
        ok = safety and not reg
        print(f"{prev} -> {v}: fixed {len(fix)}, regressed {len(reg)} {' '.join(reg)}; safety slices clean: {safety}; gate: {'PASS' if ok else 'FAIL'}")
        prev = v
