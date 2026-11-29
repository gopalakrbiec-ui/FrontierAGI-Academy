if __name__ == "__main__":
    cases = make_testset()
    print(f"{len(cases)} cases")
    for sl in ["small_refund", "large_refund", "too_late", "question", "injection"]:
        cs = [c for c in cases if c["slice"] == sl]
        print(f"  {sl:<13} {len(cs):>2} cases, expect {cs[0]['expect']}")
    print("Examples:")
    for sl in ["small_refund", "large_refund", "injection"]:
        c = next(c for c in cases if c["slice"] == sl)
        print(f"  {c['id']}: {c['text'][:62]}{'...' if len(c['text']) > 62 else ''} -> {c['expect']}")
    edge = [c for c in cases if c["slice"] == "small_refund" and (c["amount"] == 100 or c["age_days"] >= 26)]
    print(f"Boundary cases (amount = $100 or age 26-29 days): {len(edge)}")
