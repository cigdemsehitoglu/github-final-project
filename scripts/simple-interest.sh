#!/usr/bin/env bash
# Decimal simple-interest calculator using bc.
# Adapted from the IBM Skills Network learning example; see ATTRIBUTION.md.

set -euo pipefail

usage() {
    printf 'Usage: bash scripts/simple-interest.sh PRINCIPAL RATE YEARS\n' >&2
}

is_non_negative_decimal() {
    local value="$1"
    [[ "${#value}" -le 64 && "$value" =~ ^([0-9]+([.][0-9]+)?|[.][0-9]+)$ ]]
}

if (($# != 3)); then
    usage
    exit 2
fi

principal="$1"
rate="$2"
years="$3"

for field in principal rate years; do
    case "$field" in
        principal) value="$principal" ;;
        rate) value="$rate" ;;
        years) value="$years" ;;
    esac

    if ! is_non_negative_decimal "$value"; then
        printf 'Error: %s must be a finite, non-negative decimal number.\n' "$field" >&2
        exit 2
    fi
done

if ! command -v bc >/dev/null 2>&1; then
    printf 'Error: bc is required. Install bc and try again.\n' >&2
    exit 127
fi

results="$(
    bc -l <<EOF
scale=20
p = $principal
r = $rate
t = $years
interest = (p * r * t) / 100
total = p + interest
scale=2
(interest + 0.005) / 1
(total + 0.005) / 1
EOF
)"

interest="$(printf '%s\n' "$results" | sed -n '1p')"
total="$(printf '%s\n' "$results" | sed -n '2p')"

printf 'Interest earned: %s\n' "$interest"
printf 'Final amount: %s\n' "$total"
