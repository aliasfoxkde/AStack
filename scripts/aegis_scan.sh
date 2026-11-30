#!/usr/bin/env bash
set -euo pipefail

target="${1:-.}"
report="${2:-.gauntletqa/aegis-report.json}"
profile="${AEGIS_CONFIG:-pipeline}"
report_dir="$(dirname -- "$report")"

if ! command -v aegis >/dev/null 2>&1; then
  printf 'Aegis is not installed or is not on PATH.\n' >&2
  exit 127
fi

mkdir -p -- "$report_dir"
temporary_report="$(mktemp "${report}.tmp.XXXXXX")"
trap 'rm -f -- "$temporary_report"' EXIT

set +e
aegis --format json --config "$profile" scan "$target" >"$temporary_report"
status=$?
set -e

mv -- "$temporary_report" "$report"
trap - EXIT
printf 'Aegis report: %s (exit %s)\n' "$report" "$status" >&2
exit "$status"
