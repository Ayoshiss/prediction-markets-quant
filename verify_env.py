"""
Environment verification script.
Run this after `pip install -r requirements.txt` to confirm every package
imports cleanly and does what you expect.
"""

import sys


def check(label, fn):
    try:
        result = fn()
        print(f"[OK]   {label}: {result}")
        return True
    except Exception as e:
        print(f"[FAIL] {label}: {type(e).__name__}: {e}")
        return False


def main() -> int:
    print(f"Python: {sys.version.split()[0]}")
    print(f"Path:   {sys.executable}\n")

    ok = True
    ok &= check("numpy", lambda: __import__("numpy").__version__)
    ok &= check("pandas", lambda: __import__("pandas").__version__)
    ok &= check("scipy", lambda: __import__("scipy").__version__)
    ok &= check("matplotlib", lambda: __import__("matplotlib").__version__)
    ok &= check("seaborn", lambda: __import__("seaborn").__version__)
    ok &= check("scikit-learn", lambda: __import__("sklearn").__version__)
    ok &= check("statsmodels", lambda: __import__("statsmodels").__version__)
    ok &= check("jupyter", lambda: __import__("jupyter_core").__version__)
    ok &= check("requests", lambda: __import__("requests").__version__)

    print()
    if ok:
        import numpy as np
        arr = np.array([1, 2, 3, 4, 5])
        print(f"[OK]   numpy array math: mean={arr.mean()}, std={arr.std():.3f}")
        print("\nEnvironment ready.")
        return 0
    else:
        print("\nSomething is missing. Re-run: pip install -r requirements.txt")
        return 1


if __name__ == "__main__":
    sys.exit(main())
