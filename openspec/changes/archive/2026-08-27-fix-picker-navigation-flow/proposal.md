## Why

`cx` advertises navigation and refresh behavior that two picker paths do not perform, and selecting an active session terminates the command instead of letting the user recover. This makes the interactive flow inconsistent with both its headers and README.

## What Changes

- Make `←` refresh and remain in the project picker when it is already at the top level.
- Make `←` from `cx --all` return to the project picker with a freshly loaded inventory.
- After a selected session is found to have an active writer, show the existing refusal message and return to the relevant chat picker so another session can be selected.
- Add one focused runnable check for these control-flow branches.

## Capabilities

### New Capabilities

- `picker-navigation`: Defines recoverable back/refresh behavior and active-session handling for the interactive picker flows.

### Modified Capabilities

None.

## Impact

- Affected code: `cx` interactive control flow and picker checks.
- User-visible behavior: `cx` and `cx --all` remain usable after `←` or an active-writer refusal.
- Dependencies and Codex data formats: unchanged; `~/.codex` remains read-only.
