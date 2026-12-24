def pass_hat_k(n: int, c: int, k: int) -> float:
    """Probability that k randomly chosen trials (out of n, with c successes) all succeed."""
    if c < k: return 0.0
    res = 1.0
    for i in range(k):
        res *= (c - i) / (n - i)
    return res

def mean_pass_hat_k(ns: list[int], cs: list[int], k: int) -> float:
    """Average pass^k over tasks."""
    tot = 0.0
    for n, c in zip(ns, cs):
        tot += pass_hat_k(n, c, k)
    return tot / len(ns)
