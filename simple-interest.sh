#!/usr/bin/env bash
# Compatibility entry point adapted from the IBM Skills Network starter example.
# Original example author: Upkar Lidder (IBM). See ATTRIBUTION.md and LICENSE.

set -euo pipefail

script_dir="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"

if (($# == 0)); then
    read -r -p "Enter the principal amount: " principal
    read -r -p "Enter the annual rate of interest (%): " rate
    read -r -p "Enter the time period in years: " years
    set -- "$principal" "$rate" "$years"
elif (($# != 3)); then
    printf 'Usage: bash simple-interest.sh PRINCIPAL RATE YEARS\n' >&2
    exit 2
fi

exec bash "$script_dir/scripts/simple-interest.sh" "$@"
