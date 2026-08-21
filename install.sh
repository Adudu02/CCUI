#!/usr/bin/env bash
set -euo pipefail

project_dir=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
target_dir="${HOME}/.local/bin"
target="${target_dir}/cx"

case "${SHELL##*/}" in
  zsh) rc_file="${HOME}/.zshrc" ;;
  bash) rc_file="${HOME}/.bashrc" ;;
  *) rc_file="${HOME}/.profile" ;;
esac
rc_file="${CX_RC_FILE:-$rc_file}"

for command_name in python3 codex fzf; do
  if ! command -v "$command_name" >/dev/null 2>&1; then
    printf 'CCUI: falta %s en PATH.\n' "$command_name" >&2
    exit 1
  fi
done

install -d -m 0755 "$target_dir"
install -m 0755 "$project_dir/cx" "$target"

start='# >>> codex project/session picker >>>'
end='# <<< codex project/session picker <<<'
if ! grep -Fqx "$start" "$rc_file" 2>/dev/null; then
  {
    printf '\n%s\n' "$start"
    printf 'cx() { command "$HOME/.local/bin/cx" "$@"; }\n'
    printf '%s\n' "$end"
  } >> "$rc_file"
fi

printf 'CCUI instalado en %s\n' "$target"
printf 'Shell config: %s\n' "$rc_file"
printf 'Recarga con: source %q\n' "$rc_file"
printf 'Uso: cx\n'
