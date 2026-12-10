#!/usr/bin/env bash

# Stop pipelines from hiding failures in earlier commands.
set -o pipefail

# Project settings
PAIRS=600000
SEED=100
THREADS=4
MANIFEST="data/samples.tsv"
RAW_DIR="data/raw"
SUB_DIR="data/subsampled"
TEMP_DIR="data/tmp"
failed_samples=0

# Create required directories.
mkdir -p "$RAW_DIR" "$SUB_DIR" "$TEMP_DIR"

# Check that required programs are available.
for tool in prefetch fasterq-dump seqtk gzip awk diff tail; do
    if ! command -v "$tool" >/dev/null 2>&1; then
        echo "ERROR: required program not found: $tool" >&2
        exit 1
    fi
done

# Check that the sample manifest exists.
if [[ ! -s "$MANIFEST" ]]; then
    echo "ERROR: sample manifest is missing or empty: $MANIFEST" >&2
    exit 1
fi

# Report a failed sample and count the failures.
record_failure() {
    echo "FAILED: $1" >&2
    failed_samples=$((failed_samples + 1))
}

# Count records in an uncompressed four-line FASTQ file.
count_fastq() {
    awk 'END { if (NR % 4 != 0) exit 1; print NR / 4 }' "$1"
}

# Count records in a compressed FASTQ file.
count_gz_fastq() {
    gzip -cd "$1" | awk 'END { if (NR % 4 != 0) exit 1; print NR / 4 }'
}

# Compare read IDs in R1 and R2, including their order.
paired_ids_match() {
    diff -q \
        <(gzip -cd "$1" | awk 'NR % 4 == 1 { id=$1; sub(/^@/, "", id); sub(/\/[12]$/, "", id); print id }') \
        <(gzip -cd "$2" | awk 'NR % 4 == 1 { id=$1; sub(/^@/, "", id); sub(/\/[12]$/, "", id); print id }') \
        > /dev/null
}

# Read the manifest, skipping its header row.
while IFS=$'\t' read -r -u 3 sample run biosample country note; do

    # Define filenames for this isolate.
    raw1="${RAW_DIR}/${run}_1.fastq"
    raw2="${RAW_DIR}/${run}_2.fastq"
    out1="${SUB_DIR}/${sample}_R1.fastq.gz"
    out2="${SUB_DIR}/${sample}_R2.fastq.gz"
    tmp1="${out1}.tmp"
    tmp2="${out2}.tmp"

    echo "== Processing $sample ($run) at $(date +%T)"

    # Validate existing outputs before skipping a sample.
    if [[ -e "$out1" || -e "$out2" ]]; then
        if [[ -s "$out1" && -s "$out2" ]] && \
           gzip -t "$out1" "$out2" 2>/dev/null && \
           r1_count=$(count_gz_fastq "$out1") && \
           r2_count=$(count_gz_fastq "$out2") && \
           [[ "$r1_count" -eq "$PAIRS" && "$r2_count" -eq "$PAIRS" ]] && \
           paired_ids_match "$out1" "$out2"; then

            echo "Already complete: $sample ($r1_count read pairs)"
            continue
        fi

        echo "Existing outputs are incomplete or invalid; rebuilding: $sample"
        rm -f "$out1" "$out2"
    fi

    # Remove incomplete files from earlier attempts.
    rm -f "$raw1" "$raw2" "$tmp1" "$tmp2"

    # Download the SRA run.
    if ! prefetch "$run" </dev/null; then
        record_failure "prefetch: $run"
        continue
    fi

    # Convert SRA into separate forward and reverse FASTQ files.
    if ! fasterq-dump "$run" --split-files -e "$THREADS" \
        -O "$RAW_DIR" -t "$TEMP_DIR" </dev/null; then

        record_failure "fasterq-dump: $run"
        rm -f "$raw1" "$raw2"
        continue
    fi

    # Confirm that both FASTQ files were produced.
    if [[ ! -s "$raw1" || ! -s "$raw2" ]]; then
        record_failure "R1 and R2 files missing: $sample"
        rm -f "$raw1" "$raw2"
        continue
    fi

    # Check raw FASTQ structure and read counts.
    if ! raw1_count=$(count_fastq "$raw1") || \
       ! raw2_count=$(count_fastq "$raw2"); then

        record_failure "raw FASTQ structure check: $sample"
        rm -f "$raw1" "$raw2"
        continue
    fi

    if [[ "$raw1_count" -ne "$raw2_count" ]]; then
        record_failure "raw pair-count check: $sample (R1=$raw1_count, R2=$raw2_count)"
        rm -f "$raw1" "$raw2"
        continue
    fi

    # Subsample forward reads and compress them.
    if ! seqtk sample -s"$SEED" "$raw1" "$PAIRS" | gzip -c > "$tmp1"; then
        record_failure "R1 subsampling: $sample"
        rm -f "$tmp1" "$tmp2" "$raw1" "$raw2"
        continue
    fi

    # Subsample reverse reads using the SAME random seed.
    if ! seqtk sample -s"$SEED" "$raw2" "$PAIRS" | gzip -c > "$tmp2"; then
        record_failure "R2 subsampling: $sample"
        rm -f "$tmp1" "$tmp2" "$raw1" "$raw2"
        continue
    fi

    # Check compressed-file integrity.
    if ! gzip -t "$tmp1" "$tmp2"; then
        record_failure "gzip validation: $sample"
        rm -f "$tmp1" "$tmp2" "$raw1" "$raw2"
        continue
    fi

    # Count the sampled records.
    if ! r1_count=$(count_gz_fastq "$tmp1") || \
       ! r2_count=$(count_gz_fastq "$tmp2"); then

        record_failure "sampled FASTQ structure check: $sample"
        rm -f "$tmp1" "$tmp2" "$raw1" "$raw2"
        continue
    fi

    # Require exactly 600,000 reads in BOTH files.
    if [[ "$r1_count" -ne "$PAIRS" || "$r2_count" -ne "$PAIRS" ]]; then
        record_failure "read-count check: $sample (expected=$PAIRS, R1=$r1_count, R2=$r2_count)"
        rm -f "$tmp1" "$tmp2" "$raw1" "$raw2"
        continue
    fi

    # Verify that R1 and R2 contain matching read identifiers.
    if ! paired_ids_match "$tmp1" "$tmp2"; then
        record_failure "read-ID pairing check: $sample"
        rm -f "$tmp1" "$tmp2" "$raw1" "$raw2"
        continue
    fi

    # Move validated temporary files to their final filenames.
    if ! mv -f "$tmp1" "$out1" || ! mv -f "$tmp2" "$out2"; then
        record_failure "moving final files: $sample"
        rm -f "$tmp1" "$tmp2" "$out1" "$out2" "$raw1" "$raw2"
        continue
    fi

    echo "   pairs kept: R1=$r1_count R2=$r2_count"

    # Remove large intermediate FASTQ files after successful subsampling.
    rm -f "$raw1" "$raw2"

done 3< <(tail -n +2 "$MANIFEST")

echo "Finished at $(date +%T)"

if [[ "$failed_samples" -gt 0 ]]; then
    echo "$failed_samples sample(s) failed. Review the download log." >&2
    exit 1
fi
