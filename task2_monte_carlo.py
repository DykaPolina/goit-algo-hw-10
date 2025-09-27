# task2_monte_carlo.py
# Monte Carlo integration on [a,b] with optional analytic / SciPy quad check and plotting.
# CLI examples:
#   python task2_monte_carlo.py --func x2  --a 0 --b 2 --n 200000 --quad --plot
#   python task2_monte_carlo.py --func sin --a 0 --b 3.14159265 --n 200000 --plot
#   python task2_monte_carlo.py --func exp --a 0 --b 1 --n 200000

from typing import Callable
import argparse, sys, math, random

HELP_TEXT = """\
Usage examples (Monte Carlo integration):

1) Run integration with demo functions:
   python task2_monte_carlo.py --func x2  --a 0 --b 2 --n 200000 --quad --plot
   python task2_monte_carlo.py --func sin --a 0 --b 3.141592653589793 --n 200000
   python task2_monte_carlo.py --func exp --a 0 --b 1 --n 200000

2) Use from Python:
   >>> from task2_monte_carlo import monte_carlo_integral, f_x2
   >>> mc = monte_carlo_integral(f_x2, 0, 2, 200000)
   >>> mc
   2.67...

Arguments:
  --func   Function to integrate: x2 | sin | exp  (default: x2)
  --a      Lower bound of integration interval (float, default: 0.0)
  --b      Upper bound of integration interval (float, default: 2.0)
  --n      Number of random samples (int, default: 200000)
  --seed   Random seed for reproducibility (int, default: 42)
  --quad   Compare result with SciPy quad (if installed)
  --plot   Show matplotlib plot of the function and integration interval
"""

# Supported demo functions and optional analytic integrals:
def f_x2(x: float) -> float: return x*x
def F_x2(a: float, b: float) -> float: return (b**3 - a**3)/3.0

def f_sin(x: float) -> float: return math.sin(x)
def F_sin(a: float, b: float) -> float: return -math.cos(b) + math.cos(a)

def f_exp(x: float) -> float: return math.exp(x)
def F_exp(a: float, b: float) -> float: return math.exp(b) - math.exp(a)

FUNCS = {
    "x2": (f_x2, F_x2),
    "sin": (f_sin, F_sin),
    "exp": (f_exp, F_exp),
}

def monte_carlo_integral(f: Callable[[float], float], a: float, b: float, n: int, seed: int = 42) -> float:
    """Estimate ∫_a^b f(x) dx via MC using uniform samples."""
    if n <= 0: raise ValueError("n must be positive")
    rng = random.Random(seed)
    s = 0.0
    for _ in range(n):
        x = a + (b - a) * rng.random()
        s += f(x)
    return (b - a) * (s / n)

def plot_function(f: Callable[[float], float], a: float, b: float, func_name: str) -> None:
    """Plot the function and shaded integration area."""
    import numpy as np
    import matplotlib.pyplot as plt

    x = np.linspace(a - 0.5, b + 0.5, 400)
    y = [f(val) for val in x]

    fig, ax = plt.subplots()
    ax.plot(x, y, 'r', linewidth=2)

    # Fill the integration area
    ix = np.linspace(a, b, 200)
    iy = [f(val) for val in ix]
    ax.fill_between(ix, iy, color='gray', alpha=0.3)

    ax.set_xlim([x[0], x[-1]])
    ax.set_ylim([0, max(y) + 0.1])
    ax.set_xlabel('x')
    ax.set_ylabel('f(x)')
    ax.axvline(x=a, color='gray', linestyle='--')
    ax.axvline(x=b, color='gray', linestyle='--')
    ax.set_title(f'Integration of f(x) = {func_name} on [{a},{b}]')

    plt.grid()
    plt.show()

def main(argv):
    p = argparse.ArgumentParser(description="Monte Carlo integration with optional analytic check and plotting.")
    p.add_argument("--func", choices=list(FUNCS.keys()), default="x2", help="Function: x2 | sin | exp")
    p.add_argument("--a", type=float, default=0.0)
    p.add_argument("--b", type=float, default=2.0)
    p.add_argument("--n", type=int, default=200_000, help="Number of random samples")
    p.add_argument("--seed", type=int, default=42)
    p.add_argument("--quad", action="store_true", help="Also compute SciPy quad if available")
    p.add_argument("--plot", action="store_true", help="Show matplotlib plot of the function and integration interval")
    args = p.parse_args(argv)

    if len(argv) == 0:
        print(HELP_TEXT)
        return 0

    if args.a >= args.b:
        print("Require a < b.", file=sys.stderr); return 2

    f, F = FUNCS[args.func]
    mc = monte_carlo_integral(f, args.a, args.b, args.n, args.seed)
    print(f"MC estimate: {mc:.8f}  (n={args.n}, func={args.func}, [a,b]=[{args.a},{args.b}])")

    exact = F(args.a, args.b)
    print(f"Analytic:   {exact:.8f}")
    print(f"Abs error:  {abs(mc - exact):.8e}")

    if args.quad:
        try:
            import scipy.integrate as spi
            q, err = spi.quad(f, args.a, args.b)
            print(f"SciPy quad: {q:.8f}  (±{err:.1e})")
        except Exception as e:
            print(f"SciPy quad not available: {e}")

    if args.plot:
        plot_function(f, args.a, args.b, args.func)

    return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
