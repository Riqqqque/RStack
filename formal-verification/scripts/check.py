"""Check a small, reviewed equivalence or safety model with a private Z3 install."""
import re
import subprocess
import sys
from pathlib import Path

MAX_BYTES = 65536
BASE = Path(__file__).resolve()
LIB = BASE.parents[3] / "tools" / "formal-verification" / "z3-5.5.0.0"


def declarations(raw):
    if len(raw) > MAX_BYTES:
        raise ValueError("Model exceeds 64 KiB")
    source = re.sub(r";[^\n]*", "", raw.decode("utf-8-sig"))
    if not source.isascii() or any(c in source for c in '"|\\\0'):
        raise ValueError("Use ASCII symbols without strings or quoted identifiers")
    # Keep all assumptions in domain. Reject assertions and solver commands.
    depth = 0
    required = {"domain", "bad", "control"}
    for i, c in enumerate(source):
        if c == "(":
            if depth == 0:
                start = i
            depth += 1
            if depth > 128:
                raise ValueError("Excessive nesting")
        elif c == ")":
            depth -= 1
            if depth < 0:
                raise ValueError("Unbalanced parentheses")
            if depth == 0:
                form = source[start:i+1]
                if not re.match(r"\(\s*(declare-const|declare-fun|define-fun)\s", form):
                    raise ValueError("Use only declare-const, declare-fun and define-fun")
                found = re.match(r"\(\s*define-fun\s+(\S+)\s+\(\s*\)\s+Bool\s", form)
                if found:
                    required.discard(found[1])
        elif depth == 0 and not c.isspace():
            raise ValueError("Unexpected text outside a declaration")
    if depth or required:
        raise ValueError("Use balanced forms defining domain, bad and control as () Bool")
    return source


def verify(raw):
    source = declarations(raw)
    sys.path.insert(0, str(LIB))
    import z3
    if z3.get_version() != (5, 5, 0, 0):
        raise ValueError("Unexpected solver version")
    z3.set_param("memory_max_size", 384)
    z3.set_param("parallel.enable", False)
    domain, bad, control = z3.parse_smt2_string(
        source + "\n(assert domain)\n(assert bad)\n(assert control)\n")
    print("Z3", z3.get_version_string(), flush=True)
    for label, prop in [("domain", domain), ("control", control), ("bad", bad)]:
        solver = z3.Solver()
        solver.set(timeout=4000, rlimit=2_000_000, threads=1)
        solver.add(domain, prop)
        result = solver.check()
        print(label, result, flush=True)
        if result == z3.unknown:
            print("INCONCLUSIVE", solver.reason_unknown())
            return 2
        if label != "bad" and result != z3.sat:
            print("INCONCLUSIVE", "empty domain" if label == "domain" else "missed mutation")
            return 2
        if label == "bad" and result == z3.sat:
            print("COUNTEREXAMPLE in model", str(solver.model())[:1600])
            return 1
    print("NO VIOLATION in specified model only")
    return 0


def main():
    try:
        if sys.argv[1:] == ["--worker"]:
            return verify(sys.stdin.buffer.read(MAX_BYTES + 1))
        if len(sys.argv) > 2:
            raise ValueError("Usage: check.py [model.smt2] or pipe a model into stdin")
        if len(sys.argv) == 2:
            with open(sys.argv[1], "rb") as f:
                raw = f.read(MAX_BYTES + 1)
        else:
            raw = sys.stdin.buffer.read(MAX_BYTES + 1)
        result = subprocess.run([sys.executable, "-I", "-S", "-B", str(BASE), "--worker"],
                                input=raw, timeout=18, stdout=subprocess.PIPE)
        sys.stdout.buffer.write(result.stdout)
        if result.returncode == 0 and b"NO VIOLATION in specified model only" in result.stdout:
            return 0
        if result.returncode == 1 and b"COUNTEREXAMPLE in model" in result.stdout:
            return 1
        print("INCONCLUSIVE: no decisive solver result", file=sys.stderr)
    except Exception as exc:
        print("INCONCLUSIVE", type(exc).__name__, str(exc)[:320], file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
