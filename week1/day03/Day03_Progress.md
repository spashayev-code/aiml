# Day 3 Progress — Fri, April 25, 2026

**Phase:** 1 — Python
**Topic:** Control flow & functions
**Hours:** __ / 2

---

## Concepts covered

### Control flow
- `if / elif / else` — no braces, indentation is structure
- Ternary: `value_if_true if condition else value_if_false`
- Truthiness — falsy: `0, "", [], {}, None, False`; everything else truthy
- `for item in iterable:` — the universal loop
- `range(start, stop, step)` — replaces Java `for (int i=...)`
- `enumerate(seq)` — index + value together
- `zip(a, b)` — parallel iteration
- `while`, `break`, `continue`, `pass`

### Functions
- `def name(params): return value`
- Multiple return values via tuple unpacking: `a, b = func()`
- Docstrings: `"""description"""`
- Default parameter values
- Keyword arguments (call with `name=value`)
- `*args` — variable positional args (arrives as tuple)
- `**kwargs` — variable keyword args (arrives as dict)
- LEGB scope rule: Local → Enclosing → Global → Built-in

### Lambdas
- `lambda x: expression` — anonymous one-liner
- Common use: `sorted(seq, key=lambda x: x["field"])`
- Prefer list comprehensions over `map(lambda ...)` / `filter(lambda ...)`

---

## Hands-on completed

- [x] `analyze_csv()` function — parses any CSV, returns row count, columns, numeric summary (min/max/mean/std), missing counts
- [x] Tested on `Salaries.csv`
- [x] Tested on `USA_Housing.csv`

---

## Exercises attempted

- [ ] FizzBuzz
- [ ] Palindrome checker
- [ ] Flatten nested list (recursive)
- [ ] Add median to analyze_csv
- [ ] Sort dict by value with lambda

---

## Java → Python highlights

| Java | Python |
|---|---|
| `if/else if/else {}` | `if/elif/else:` |
| `x > 0 ? "a" : "b"` | `"a" if x > 0 else "b"` |
| `for (int i=0; i<n; i++)` | `for i in range(n):` |
| Method overloading | Default params + `*args` + `**kwargs` |
| `(x) -> x * 2` | `lambda x: x * 2` |
| `Object... args` | `*args` |

---

## Tomorrow — Day 4 (Sat, April 26)

- **Topic:** OOP in Python — classes, inheritance, dunder methods
- **Resource:** Real Python tutorials — https://realpython.com/
- **Hands-on:** Port a small Java class hierarchy to Python
- **Deliverable:** `week1/day04/04-OOP.ipynb` pushed to GitHub
