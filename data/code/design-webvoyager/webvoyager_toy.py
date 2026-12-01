# A toy version of WebVoyager's loop on a made-up shop site: observe (screenshot with numbered marks on
# interactive elements), think, act (click / type / scroll / answer), repeat up to a step limit. It also shows
# context clipping: keep only the last 3 observations but the full history of thoughts and actions.
# Token counts are rough (1,000 per screenshot, 30 per thought/action); no model or browser is used.
PAGES = {
  "home":    {1: "search box", 2: "Deals link", 3: "Account"},
  "results": {1: "Ink cartridge XL $24", 2: "Ink cartridge $15", 3: "Next page"},
  "product": {1: "Add to cart", 2: "Reviews (4.6)", 3: "Back"},
}
PLAN = [  # page, thought, action
  ("home", "I need to search for printer ink.", "type [1] 'printer ink XL'"),
  ("results", "The XL cartridge looks right; open it.", "click [1]"),
  ("product", "Check reviews before answering.", "click [2]"),
  ("product", "Rated 4.6; scroll to confirm the price.", "scroll down"),
  ("product", "I have both facts.", "answer: XL cartridge, $24, rated 4.6"),
]
def run(clip, show=False):
    obs, hist, total = [], [], 0
    for step, (page, thought, action) in enumerate(PLAN, 1):
        obs.append(page); hist.append((thought, action))
        kept = obs[-3:] if clip else obs
        total += 1000 * len(kept) + 30 * 2 * len(hist)
        if show:
            marks = ", ".join(f"[{k}] {v}" for k, v in PAGES[page].items())
            print(f"step {step} on {page:<8} sees {marks}\n         thinks: {thought} -> {action}")
    return total
t1 = run(False, show=True)
t2 = run(True)
print(f"input tokens over the task: no clipping {t1:,} | keep last 3 screenshots {t2:,} ({1 - t2 / t1:.0%} fewer)")
