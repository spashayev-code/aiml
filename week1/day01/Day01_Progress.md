# Day 1 Progress — Wed, April 22, 2026

**Phase:** 1 — Python
**Topic:** Environment setup + Python basics review
**Hours:** 2 / 2

---

## Setup completed

- Anaconda installed (bundles Python 3.11 + ~250 data-science libraries + `conda` package manager)
- VS Code installed with extensions: Python, Jupyter, Pylance
- Created conda env `aiml` with: numpy, pandas, matplotlib, seaborn, scikit-learn, jupyterlab, ipykernel
- GitHub repo `aiml-learning-path` created
- First Jupyter notebook `week01/day01_hello.ipynb` created and run

## Concepts learned

### Tooling
- **Anaconda** = Python distribution + 250 pre-installed data libs + `conda` env/package manager
- **pip** = Python's standard package installer (pulls from PyPI). Pip handles only Python packages.
- **conda** = more powerful — handles Python + non-Python deps (CUDA, C libs). Use `conda` first for ML libs, fall back to `pip` for newer libraries (LangChain, OpenAI).
- **Jupyter Notebook (.ipynb)** = file with code cells + markdown cells, run interactively. Output appears under each cell.
- **.py vs .ipynb** = `.py` for production / reusable code, `.ipynb` for exploration / learning. VS Code supports both.

### Conda commands
```bash
conda create -n aiml python=3.11 -y     # create env
conda activate aiml                      # enter env
conda deactivate                         # leave env
conda info --envs                        # list all envs (* = active)
conda list                               # all packages in active env
conda list numpy                         # one package
pip list                                 # all pip-installed packages
pip freeze > requirements.txt            # save deps to file
python -c "import numpy; print(numpy.__version__)"   # check version
```

### Jupyter
- Run a cell: **Shift+Enter**
- Variables ARE shared across cells (one kernel = one Python process)
- Cell number `In [N]:` shows execution order; `In [ ]:` = never run
- Restart Kernel and Run All — wipes and reruns top-to-bottom in order
- `%who` / `%whos` — list variables currently in memory
- `obj?` — show docstring; `obj??` — show source code
- `Shift+Tab` inside `func(` — show signature tooltip
- `Tab` — autocomplete

### Python basics covered
- **Iterable** = anything you can put on the right side of `for x in ___:`. Lists, tuples, sets, dicts, strings, ranges, files. Java analogy: anything implementing `java.lang.Iterable`.
- **map(func, iterable)** = apply `func` to every element. Returns a lazy iterator — wrap in `list()` to materialize.
- **filter(func, iterable)** = keep elements where `func(x)` is truthy. `filter(None, seq)` drops all falsy values.
- **lambda x: expression** = anonymous one-line function. Same as `Function<X, Y>` lambda in Java.
- **List comprehension** `[expr for x in seq if cond]` = Pythonic alternative to `map`+`filter`. Usually preferred.
- **Common pitfall:** `[lambda x: x**2 for x in seq]` creates a list of FUNCTIONS, not values. Use `[x**2 for x in seq]` instead.

### Java → Python cheat sheet (so far)
| Java | Python |
|---|---|
| `List<Integer>` | `list` (e.g., `[1, 2, 3]`) |
| `Set<T>` | `set` (e.g., `{1, 2}`) |
| `Map<K, V>` | `dict` (e.g., `{"a": 1}`) |
| `for (T x : list)` | `for x in list:` |
| `list.stream().map(f).collect(toList())` | `list(map(f, lst))` or `[f(x) for x in lst]` |
| `list.stream().filter(p).collect(toList())` | `list(filter(p, lst))` or `[x for x in lst if p(x)]` |
| `(x) -> x * 2` | `lambda x: x * 2` |
| `pip` ≈ Maven (Python only) | |
| `conda` ≈ Maven + JDK + native deps | |

---

## Tomorrow — Day 2 (Thu, April 23)

- **Topic:** Python data structures (lists, dicts, tuples, sets)
- **Resource:** Udemy Portilla course, Section 3
- **Hands-on:** Solve 10 HackerRank Python problems
- **Deliverable:** `week01/day02_data_structures.ipynb` pushed to GitHub

---

## Status

Mark Day 1 as **Done** in the AI_ML_Study_Plan_12Weeks.xlsx → Daily Schedule tab → row 2 → column K.
