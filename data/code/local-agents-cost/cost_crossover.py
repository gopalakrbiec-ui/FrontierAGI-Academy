# Monthly cost of running the refund agent three ways, by volume. Example prices only:
# none of these is a quote from a provider. Labour for running your own servers is included.
TOKENS_IN, TOKENS_OUT = 6_000, 600          # per task (example)
API_IN, API_OUT = 3.00, 15.00                # $ per million tokens, frontier API (example)
SMALL_API_IN, SMALL_API_OUT = 0.20, 0.80     # $ per million, hosted open model via an API (example)
GPU_HOUR = 2.50                              # $ per GPU-hour, rented (example)
GPUS = 2                                     # always-on GPUs for a mid-size open model (example)
TASKS_PER_GPU_HOUR = 1_500                   # throughput with batching (illustrative)
OPS_PER_MONTH = 6_000                        # share of an engineer to run it, $ (example)
DEVICE_COST, DEVICE_MONTHS = 1_600, 36       # laptop upgrade per user, amortised (example)
USERS = 50

def api(n, i, o): return n * (TOKENS_IN * i + TOKENS_OUT * o) / 1e6
def self_hosted(n):
    hours = 730
    extra = max(0, n / TASKS_PER_GPU_HOUR - GPUS * hours) * GPU_HOUR   # burst capacity beyond the base GPUs
    return GPUS * hours * GPU_HOUR + extra + OPS_PER_MONTH
def money(v): return '$' + format(round(v), ',')
def on_device(n): return USERS * DEVICE_COST / DEVICE_MONTHS

print(f"{'tasks/month':>12} {'frontier API':>13} {'open via API':>13} {'self-hosted':>12} {'on-device':>10}")
for n in (10_000, 100_000, 500_000, 1_000_000, 5_000_000):
    print(f"{n:>12,} {money(api(n, API_IN, API_OUT)):>13} {money(api(n, SMALL_API_IN, SMALL_API_OUT)):>13} {money(self_hosted(n)):>12} {money(on_device(n)):>10}")
cross = next(n for n in range(10_000, 20_000_000, 10_000) if self_hosted(n) < api(n, API_IN, API_OUT))
print(f"Self-hosting beats the frontier API above about {cross:,} tasks/month with these inputs.")
print("On-device cost is per user, not per task: it only fits when each user runs their own agent.")
