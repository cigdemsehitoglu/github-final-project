#!/usr/bin/env bash
set -Eeuo pipefail

script_dir="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../scripts" && pwd)"
calculator="$script_dir/simple-interest.sh"

command -v bc >/dev/null 2>&1 || {
    printf 'bc is required to run the Bash calculator tests.\n' >&2
    exit 127
}

output=$(bash "$calculator" 1000 5 2)
grep -Fqx 'Interest earned: 100.00' <<< "$output"
grep -Fqx 'Final amount: 1100.00' <<< "$output"

output=$(bash "$calculator" 1250.50 5 2)
grep -Fqx 'Interest earned: 125.05' <<< "$output"
grep -Fqx 'Final amount: 1375.55' <<< "$output"

output=$(bash "$calculator" 1 0.5 1)
grep -Fqx 'Interest earned: 0.01' <<< "$output"
grep -Fqx 'Final amount: 1.01' <<< "$output"

if bash "$calculator" -1000 5 2 >/dev/null 2>&1; then
    printf 'Negative principal was not rejected.\n' >&2
    exit 1
fi

if bash "$calculator" 1000 abc 2 >/dev/null 2>&1; then
    printf 'Non-numeric rate was not rejected.\n' >&2
    exit 1
fi

printf 'Bash calculator tests passed.\n'
