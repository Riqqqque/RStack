# Local solver

Use the repository's own verifier first if it models the code directly. For a compact mathematical model on this PC, run the isolated, pinned Z3 helper. It accepts a reviewed SMT-LIB file or text on standard input. No package install, PATH edit, API key or external service is needed. Avoid sending repository code or private data to a remote checker.

~~~powershell
$skill = Join-Path $HOME '.claude\skills\formal-verification'
python -I -S -B "$skill\scripts\check.py" "$skill\references\average.smt2"
$LASTEXITCODE
~~~

Replace the last argument with your model path or pipe a PowerShell single-quoted here-string into the command without a file argument. Use one model per property. Only declare-const, declare-fun and define-fun are accepted. Use ordinary ASCII identifiers. Define exactly these three zero-argument Boolean functions with the syntax in [average.smt2](average.smt2).

- **domain** captures the real preconditions. Encode any adjusted guard in the candidate itself, including its fallback. Prove or test that actual callers satisfy your assumptions.
- **bad** is the event you want to rule out. Examples include different return values, a new out-of-bounds index or two owners. Model error outcomes explicitly. Do not assume away overflow, division by zero or an invalid operation just because the solver gives it a value.
- **control** repeats the same property with an intentionally faulty candidate under the same inputs. This must yield a real reachable violation. Avoid a constant true control. Review the control against the candidate and expected result.

The helper checks that domain is satisfiable and that domain AND control has a witness before asking whether domain AND bad is satisfiable. Exit 0 with bad unsat rules out the modeled failure. Exit 1 with COUNTEREXAMPLE gives a model to replay. Treat every other outcome, unexpected diagnostic or incomplete output as inconclusive. Do not silently increase the safety limits of 64 KiB input, one solver thread, 384 MiB solver memory target, 4 seconds per query and 18 seconds per worker.

The example computes the floor of the mean of two unsigned 32-bit values. The reference widens before summing. The candidate uses common bits plus half the differing bits. The control sums in 32 bits, losing the carry. This proof covers all pairs in that unsigned model. Signed arithmetic, language-specific promotions and actual implementations need their own checks. For IEEE floating point include NaNs, infinities, signed zero and relevant rounding or fusion. Use bit-vectors for wrapping integers and the correct signed operations for comparisons, shifts and division.

The checker uses the private package in ~/.claude/tools/formal-verification/z3-5.5.0.0. The Windows x64 wheel hash is in scripts/requirements-win-x64.txt. If unavailable, use a suitable existing checker or report the gap. Never execute untrusted models or scripts blindly.
