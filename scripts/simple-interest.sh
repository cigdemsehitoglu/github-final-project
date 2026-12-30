#!/usr/bin/env bash
# Adapted from the IBM Developer Skills Network learning repository.
# Original author attribution: Upkar Lidder (IBM). See NOTICE.md and LICENSE.
# Modified for validated decimal input and explicit rounding.

set -Eeuo pipefail
export LC_ALL=C

fail() {
    printf 'Error: %s\n' "$1" >&2
    exit 2
}

is_non_negative_decimal() {
    [[ "$1" =~ ^([0-9]+([.][0-9]*)?|[.][0-9]+)$ ]]
}

round_to_cents() {
    local raw_amount="$1"
    local rounded_cents whole_part fractional_part

    rounded_cents=$(bc <<< "scale=20; value = ($raw_amount * 100) + 0.5; scale=0; value / 1") || return 1
    whole_part=$(bc <<< "$rounded_cents / 100") || return 1
    fractional_part=$(bc <<< "$rounded_cents % 100") || return 1
    printf '%s.%02d' "$whole_part" "$fractional_part"
}

if ! command -v bc >/dev/null 2>&1; then
    fail "bc is required. Install bc and try again."
fi

if [[ "$#" -eq 3 ]]; then
    principal="$1"
    rate="$2"
    years="$3"
elif [[ "$#" -eq 0 ]]; then
    read -r -p 'Enter the principal: ' principal || fail 'Principal input is required.'
    read -r -p 'Enter annual rate of interest (%): ' rate ||
        fail 'Rate input is required.'
    read -r -p 'Enter time period in years: ' years ||
        fail 'Duration input is required.'
else
    fail 'Usage: simple-interest.sh [PRINCIPAL RATE YEARS]'
fi

for item in "principal:$principal" "rate:$rate" "years:$years"; do
    field_name="${item%%:*}"
    field_value="${item#*:}"
    is_non_negative_decimal "$field_value" ||
        fail "$field_name must be a finite, non-negative decimal number."
done

interest=$(bc -l <<< "scale=20; ($principal * $rate * $years) / 100") ||
    fail 'Unable to calculate simple interest.'
final_amount=$(bc -l <<< "scale=20; $principal + $interest") ||
    fail 'Unable to calculate the final amount.'

interest_display=$(round_to_cents "$interest") || fail 'Unable to format interest.'
final_display=$(round_to_cents "$final_amount") ||
    fail 'Unable to format the final amount.'

printf 'Interest earned: %s\n' "$interest_display"
printf 'Final amount: %s\n' "$final_display"
