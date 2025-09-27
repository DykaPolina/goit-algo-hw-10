# task1_coins.py
# Change-making: greedy vs dynamic programming for coin set [50,25,10,5,2,1].
# CLI:
#   python task1_coins.py --amount 113 --method greedy
#   python task1_coins.py --amount 113 --method dp
#   python task1_coins.py --compare 1000 5000 10000 50000

from typing import Dict, List
import argparse, sys, time

DEFAULT_COINS = [50, 25, 10, 5, 2, 1]

HELP_TEXT = """\
Usage examples (Coins):

1) Greedy vs DP:
   python task1_coins.py --amount 113 --method greedy
   python task1_coins.py --amount 113 --method dp

2) Compare performance on multiple amounts:
   python task1_coins.py --compare 1000 5000 10000 50000

3) Use from Python:
   >>> from task1_coins import find_coins_greedy, find_min_coins
   >>> find_coins_greedy(113)
   {50: 2, 10: 1, 2: 1, 1: 1}
   >>> find_min_coins(113)
   {50: 2, 10: 1, 2: 1, 1: 1}

Arguments:
  --amount   Target sum to change (int)
  --method   Algorithm to use: greedy | dp
  --compare  One or more amounts to benchmark performance
"""

def find_coins_greedy(amount: int, coins: List[int] = None) -> Dict[int, int]:
    """Greedy: pick largest coin first (works optimally for canonical sets like [50,25,10,5,2,1])."""
    if coins is None: coins = DEFAULT_COINS
    coins = sorted(coins, reverse=True)
    res: Dict[int,int] = {}
    remain = amount
    for c in coins:
        if remain <= 0: break
        cnt, remain = divmod(remain, c)
        if cnt: res[c] = cnt
    if remain != 0:
        # Not representable – for this coin set it won’t happen, but keep explicit.
        raise ValueError("Amount not representable with given coins")
    return res

def find_min_coins(amount: int, coins: List[int] = None) -> Dict[int, int]:
    """DP: returns a dict with minimal coin count for any coin set."""
    if coins is None: coins = DEFAULT_COINS
    maxv = amount + 1
    dp = [0] + [maxv]*amount      # dp[s] = min #coins to make sum s
    prev = [-1]*(amount+1)        # prev coin used
    for c in coins:
        for s in range(c, amount+1):
            if dp[s-c] + 1 < dp[s]:
                dp[s] = dp[s-c] + 1
                prev[s] = c
    if dp[amount] == maxv:
        raise ValueError("Amount not representable with given coins")
    # reconstruct
    res: Dict[int,int] = {}
    s = amount
    while s > 0:
        c = prev[s]
        res[c] = res.get(c, 0) + 1
        s -= c
    return res

def _format_solution(sol: Dict[int,int]) -> str:
    return "{" + ", ".join(f"{k}: {v}" for k,v in sorted(sol.items(), reverse=True)) + "}"

def compare(amounts: List[int], coins: List[int] = None) -> None:
    """Quick timing comparison."""
    if coins is None: coins = DEFAULT_COINS
    print("amount, greedy_ms, dp_ms, greedy_count, dp_count")
    for A in amounts:
        t0 = time.perf_counter(); g = find_coins_greedy(A, coins); t1 = time.perf_counter()
        d0 = time.perf_counter(); d = find_min_coins(A, coins); d1 = time.perf_counter()
        print(f"{A}, {1000*(t1-t0):.3f}, {1000*(d1-d0):.3f}, {sum(g.values())}, {sum(d.values())}")

def main(argv: List[str]) -> int:
    p = argparse.ArgumentParser(description="Change-making: greedy vs DP.", add_help=True)
    p.add_argument("--amount", type=int, help="Target sum (e.g., 113).")
    p.add_argument("--method", choices=["greedy","dp"], help="Algorithm to use.")
    p.add_argument("--compare", nargs="*", type=int, help="Compare on amounts, e.g., --compare 1000 5000 10000")
    args = p.parse_args(argv)
    if len(argv) == 0:
        print(HELP_TEXT); return 0

    if args.compare:
        compare(args.compare); return 0

    if args.amount is None or args.method is None:
        print(HELP_TEXT); return 0

    if args.amount < 0:
        print("Amount must be non-negative.", file=sys.stderr); return 2

    if args.method == "greedy":
        sol = find_coins_greedy(args.amount)
    else:
        sol = find_min_coins(args.amount)
    print(_format_solution(sol))
    return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
