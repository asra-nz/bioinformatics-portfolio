#!/usr/bin/env bash

# Validate all six paired-end FASTQ datasets
set -o pipefail
shopt -s nullglob

status=0
r1_files=(data/subsampled/*_R1.fastq.gz)
r2_files=(data/subsampled/*_R2.fastq.gz)

# Check that six forward and six reverse files exist
if [[ ${#r1_files[@]} -ne 6 || ${#r2_files[@]} -ne 6 ]]; then
    echo "ERROR: Expected 6 R1 and 6 R2 files."
    exit 1
fi

for r1 in "${r1_files[@]}"; do

    r2="${r1/_R1.fastq.gz/_R2.fastq.gz}"
    sample=$(basename "$r1" _R1.fastq.gz)

    # Check that the matching R2 file exists
    if [[ ! -s "$r2" ]]; then
        echo "MISSING R2: $sample"
        status=1
        continue
    fi

    # Check gzip integrity
    if ! gzip -t "$r1" "$r2"; then
        echo "BAD COMPRESSION: $sample"
        status=1
        continue
    fi

    # Count FASTQ records
    n1=$(gzip -cd "$r1" | awk 'END {
        if (NR % 4 != 0) exit 1
        print NR/4
    }') || {
        echo "BAD R1 FORMAT: $sample"
        status=1
        continue
    }

    n2=$(gzip -cd "$r2" | awk 'END {
        if (NR % 4 != 0) exit 1
        print NR/4
    }') || {
        echo "BAD R2 FORMAT: $sample"
        status=1
        continue
    }

    # Compare read identifiers in corresponding positions
    mism=$(paste \
        <(gzip -cd "$r1" | awk 'NR % 4 == 1 {
            id=$1
            sub(/^@/, "", id)
            sub(/\/[12]$/, "", id)
            print id
        }') \
        <(gzip -cd "$r2" | awk 'NR % 4 == 1 {
            id=$1
            sub(/^@/, "", id)
            sub(/\/[12]$/, "", id)
            print id
        }') |
        awk '$1 != $2 {bad++} END {print bad+0}') || {
            echo "READ-ID COMPARISON ERROR: $sample"
            status=1
            continue
        }

    printf "%-14s R1=%s R2=%s ID mismatches=%s\n" \
        "$sample" "$n1" "$n2" "$mism"

    if [[ "$n1" -ne 600000 || "$n2" -ne 600000 || "$mism" -ne 0 ]]; then
        status=1
    fi

done

if [[ "$status" -eq 0 ]]; then
    echo "ALL SIX ISOLATES PASSED."
else
    echo "PROBLEMS FOUND. Review the output."
fi

exit "$status"
