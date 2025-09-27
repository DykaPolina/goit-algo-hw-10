# Algorithms: Greedy, Dynamic Programming & Monte Carlo

This repository contains two independent scripts:

1. **Change-making problem: Greedy vs Dynamic Programming**  
   - Greedy algorithm: always picks the largest available coin first.  
   - Dynamic programming algorithm: guarantees the minimal number of coins for any coin system.  
   - Both return a dictionary of coin denominations and their counts.

2. **Monte Carlo integration**  
   - Approximates the integral of a function on `[a, b]` by random sampling.  
   - Includes demo functions (`x^2`, `sin`, `exp`) with analytic integrals for validation.  
   - Optionally compares results with SciPy’s `quad`.  
   - Can plot the function with shaded integration area (`--plot`).

---

## Usage

### Task 1 – Coins

```bash
python task1_coins.py --amount 113 --method greedy   # Greedy solution
python task1_coins.py --amount 113 --method dp       # Dynamic programming solution
python task1_coins.py --compare 1000 5000 10000 50000  # Timing comparison
````

Example output:

```bash
{50: 2, 10: 1, 2: 1, 1: 1}
```

### Task 2 – Monte Carlo integration

```bash
python task2_monte_carlo.py --func x2 --a 0 --b 2 --n 200000 --quad
python task2_monte_carlo.py --func sin --a 0 --b 3.141592653589793 --n 200000
python task2_monte_carlo.py --func exp --a 0 --b 1 --n 200000
python task2_monte_carlo.py --func x2 --a 0 --b 2 --n 200000 --plot   # with visualization
```

Example outputs with `n=200000`:

```bash
f(x) = x^2 on [0,2]
MC estimate: 2.67137638
Analytic:   2.66666667
Abs error:  4.71e-03

f(x) = sin(x) on [0,π]
MC estimate: 1.99743208
Analytic:   2.00000000
Abs error:  2.57e-03

f(x) = exp(x) on [0,1]
MC estimate: 1.71910614
Analytic:   1.71828183
Abs error:  8.24e-04
```

---

## Notes

* For the canonical coin system `[50,25,10,5,2,1]`, greedy and DP give the same results.
* For arbitrary coin systems, greedy may fail while DP remains correct.
* Complexity:

  * Greedy is very fast (linear in the number of coins used).
  * DP is `O(A·k)` (A = amount, k = number of coin types), but always optimal.
* Monte Carlo integration converges with error ~ `O(1/√n)`. Larger `n` gives more accurate estimates.
* Validation is possible through analytic formulas or SciPy’s `quad`.
* Visualization (`--plot`) helps illustrate the function and integration area.

---

## Conclusions

### Task 1 – Coins

* For the canonical coin system `[50,25,10,5,2,1]`, both greedy and dynamic programming algorithms always produce the same optimal result (minimum number of coins).
* Greedy is extremely fast even for large amounts (≈0.001–0.002 ms).
* DP scales linearly with the target amount `A` (`O(A·k)`): e.g., for 50,000 the runtime is ~19 ms.
* Conclusion: for canonical coin systems greedy is preferable; for non-canonical systems DP is required to guarantee optimality.

### Task 2 – Monte Carlo integration

* For all tested functions, the Monte Carlo estimate is very close to the exact analytic value.
* The absolute error decreases as the number of samples `n` increases (`O(1/√n)`).
* Example: with `n=200000`, the error was ~0.0047 for `x^2`, ~0.0026 for `sin(x)`, and less than 0.001 for `exp(x)`.
* Visualization (`--plot`) clearly shows the function and the shaded integration region.
* Conclusion: Monte Carlo is reliable for approximation and practical when analytic integration is difficult, with accuracy controlled by `n`.
