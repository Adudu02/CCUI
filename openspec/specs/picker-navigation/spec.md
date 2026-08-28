# picker-navigation Specification

## Purpose

Keep `cx` interactive pickers recoverable and consistent when users navigate backward, refresh inventory, or select a session held by another Codex writer.

## Requirements

### Requirement: Back navigation refreshes the destination picker

The system SHALL reload the session inventory before redisplaying a picker reached with `←`.

#### Scenario: Refresh the top-level project picker
- **WHEN** the user presses `←` in the project picker
- **THEN** the system reloads the inventory and redisplays the project picker instead of exiting

#### Scenario: Return from a project chat list
- **WHEN** the user presses `←` in a project-scoped chat picker
- **THEN** the system reloads the inventory and redisplays the project picker

#### Scenario: Return from the all-chats list
- **WHEN** the user presses `←` in the `cx --all` chat picker
- **THEN** the system reloads the inventory and displays the project picker

### Requirement: Active-writer refusal is recoverable in chat pickers

The system MUST refuse to resume a session held by another Codex writer and SHALL keep the current interactive selection flow available.

#### Scenario: Active session selected from a project
- **WHEN** the user selects an active session from a project-scoped chat picker
- **THEN** the system displays the active-writer refusal, reloads the inventory, and redisplays that project's chat picker

#### Scenario: Active session selected from all chats
- **WHEN** the user selects an active session from the `cx --all` chat picker
- **THEN** the system displays the active-writer refusal, reloads the inventory, and redisplays the all-chats picker

### Requirement: Cancellation and non-interactive failure behavior remain stable

The system SHALL continue to cancel on Esc or Ctrl-C, and the recoverable picker behavior SHALL NOT change the direct `cx --last` error outcome.

#### Scenario: Picker cancellation
- **WHEN** the user cancels an interactive picker with Esc or Ctrl-C
- **THEN** the command exits without opening a session

#### Scenario: Active latest session
- **WHEN** `cx --last` resolves to a session held by another Codex writer
- **THEN** the system refuses the resume and exits with a failure status
