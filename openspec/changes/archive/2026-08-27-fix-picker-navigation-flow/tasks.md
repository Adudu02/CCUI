## 1. Recoverable picker flow

- [x] 1.1 Give `open_session()` a distinct active-writer result while retaining its last-moment lock check, and verify `cx --last` still converts that result into a nonzero command exit.
- [x] 1.2 Reuse the existing inventory and picker functions in minimal loops so project-level `←` refreshes in place, `cx --all` `←` enters the project flow, and active-writer results redisplay the same chat scope; verify Esc/Ctrl-C and other errors still exit.

## 2. Focused verification

- [x] 2.1 Add one standard-library control-flow test file that loads the extensionless `cx` script and stubs inventory, picker, and open calls; verify the three `←` paths, both recoverable active-session paths, cancellation, and the `cx --last` failure path.
- [x] 2.2 Run the focused test, Python syntax compilation, and `git diff --check`; verify the diff touches only `cx`, the single test file, and the approved OpenSpec artifacts, with no dependency or `~/.codex` data changes.
