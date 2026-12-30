#!/usr/bin/env bash
set -euo pipefail

root_dir="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
calculator="$root_dir/scripts/simple-interest.sh"

output="$(bash "$calculator" 1000 5 2)"
grep -Fq "Interest earned: 100.00" <<<"$output"
grep -Fq "Final amount: 1100.00" <<<"$output"

decimal_output="$(bash "$calculator" 1250.50 5 2)"
grep -Fq "Interest earned: 125.05" <<<"$decimal_output"
grep -Fq "Final amount: 1375.55" <<<"$decimal_output"

if bash "$calculator" -1000 5 2 >/dev/null 2>&1; then
    printf 'Expected a negative principal to be rejected.\n' >&2
    exit 1
fi

if bash "$calculator" 1000 5 abc >/dev/null 2>&1; then
    printf 'Expected a non-numeric duration to be rejected.\n' >&2
    exit 1
fi

legacy_output="$(printf '1000\n5\n2\n' | bash "$root_dir/simple-interest.sh")"
grep -Fq "Interest earned: 100.00" <<<"$legacy_output"
grep -Fq "Final amount: 1100.00" <<<"$legacy_output"

printf 'Bash calculator tests passed.\n'
