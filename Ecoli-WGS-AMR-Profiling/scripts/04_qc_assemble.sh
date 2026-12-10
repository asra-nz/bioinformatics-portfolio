#!/usr/bin/env bash

# fastp trimming/QC followed by MEGAHIT genome assembly
set -o pipefail

MANIFEST="data/samples.tsv"
THREADS_FASTP=4
THREADS_MEGAHIT=2
MEGAHIT_MEM=0.6

failed=0

# Create required directories
mkdir -p data/trimmed results/fastp results/multiqc assemblies logs

# Check required programs
for tool in fastp megahit multiqc gzip; do
    if ! command -v "$tool" >/dev/null 2>&1; then
        echo "ERROR: $tool not found"
        exit 1
    fi
done

echo "fastp: $(fastp --version 2>&1)"
echo "MEGAHIT: $(megahit --version 2>&1 | head -1)"

# Confirm manifest exists
if [[ ! -s "$MANIFEST" ]]; then
    echo "ERROR: Sample manifest missing."
    exit 1
fi

# Process isolates sequentially
while IFS=$'\t' read -r -u 3 sample run biosample country note; do

    # Define input, trimmed and assembly paths
    r1="data/subsampled/${sample}_R1.fastq.gz"
    r2="data/subsampled/${sample}_R2.fastq.gz"

    t1="data/trimmed/${sample}_R1.fastq.gz"
    t2="data/trimmed/${sample}_R2.fastq.gz"

    asm="assemblies/${sample}.fasta"
    outdir="assemblies/${sample}_megahit"

    echo "== Processing $sample at $(date +%T)"

    # Skip an existing assembly
    if [[ -s "$asm" ]] && grep -q '^>' "$asm"; then
        echo "Already assembled: $sample"
        continue
    fi

    # Check original input files
    if [[ ! -s "$r1" || ! -s "$r2" ]]; then
        echo "FAILED: Missing input reads for $sample"
        failed=$((failed + 1))
        continue
    fi

    # Reuse valid fastp outputs when available
    if [[ -s "$t1" && -s "$t2" && \
          -s "results/fastp/${sample}.json" ]] && \
          gzip -t "$t1" "$t2"; then

        echo "   fastp output already present."

    else

        echo "   Running fastp..."

        rm -f "$t1" "$t2"

        if ! fastp \
            -i "$r1" \
            -I "$r2" \
            -o "$t1" \
            -O "$t2" \
            --detect_adapter_for_pe \
            --thread "$THREADS_FASTP" \
            --html "results/fastp/${sample}.html" \
            --json "results/fastp/${sample}.json" \
            </dev/null > "logs/fastp_${sample}.log" 2>&1; then

            echo "FAILED fastp: $sample"
            failed=$((failed + 1))
            continue
        fi
    fi

    # Validate trimmed FASTQ files
    if [[ ! -s "$t1" || ! -s "$t2" ]] || \
       ! gzip -t "$t1" "$t2"; then

        echo "FAILED: Trimmed FASTQ validation for $sample"
        failed=$((failed + 1))
        continue
    fi

    echo "   fastp validation passed."

    # Remove incomplete previous MEGAHIT output
    rm -rf "$outdir"

    # Run paired-end genome assembly
    if ! megahit \
        -1 "$t1" \
        -2 "$t2" \
        -o "$outdir" \
        -t "$THREADS_MEGAHIT" \
        -m "$MEGAHIT_MEM" \
        --mem-flag 0 \
        --min-contig-len 200 \
        </dev/null > "logs/megahit_${sample}.log" 2>&1; then

        echo "FAILED MEGAHIT: $sample"
        tail -n 15 "logs/megahit_${sample}.log"
        failed=$((failed + 1))
        continue
    fi

    # Verify the assembled contigs
    contigs="$outdir/final.contigs.fa"

    if [[ ! -s "$contigs" ]] || ! grep -q '^>' "$contigs"; then
        echo "FAILED: No valid contigs for $sample"
        failed=$((failed + 1))
        continue
    fi

    # Save the final assembly safely
    if ! cp "$contigs" "${asm}.tmp" || \
       ! mv -f "${asm}.tmp" "$asm"; then

        echo "FAILED: Could not save assembly for $sample"
        rm -f "${asm}.tmp"
        failed=$((failed + 1))
        continue
    fi

    # Report assembly results
    echo "   Assembly completed: $asm"
    echo "   Contigs: $(grep -c '^>' "$asm")"
    echo "   Total bases: $(awk '!/^>/ {total+=length($0)} END {print total}' "$asm")"
    echo "   Completed at $(date +%T)"

done 3< <(tail -n +2 "$MANIFEST")

# Combine fastp reports
echo "===== GENERATING MULTIQC REPORT ====="

if multiqc results/fastp -o results/multiqc -f \
    > logs/multiqc.log 2>&1; then

    echo "MultiQC report generated."
else
    echo "WARNING: MultiQC failed. Check logs/multiqc.log"
    failed=$((failed + 1))
fi

# Final summary
echo "================================"
echo "Workflow finished: $(date +%T)"
echo "Failures: $failed"
echo "================================"

[[ "$failed" -eq 0 ]]
