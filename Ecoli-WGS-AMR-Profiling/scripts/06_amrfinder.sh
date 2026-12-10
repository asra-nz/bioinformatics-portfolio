#!/usr/bin/env bash

set -u

PROJECT_DIR="$HOME/bioinformatics-portfolio/Ecoli-WGS-AMR-Profiling"
cd "$PROJECT_DIR" || exit 1

samples=(
    Ec-1008-PK
    Ec-1010-PK
    Ec-1013-PK
    Ec-1048-PK
    Ec-1065-PK
    Ec-1067-PK
)

summary="results/amr/amrfinder_run_summary.tsv"

printf "Sample\tStatus\tExit_code\tAMR_findings\n" > "$summary"

for sample in "${samples[@]}"; do

    fasta="assemblies/${sample}.fasta"
    output="results/amr/${sample}.tsv"
    logfile="logs/amr/${sample}.log"

    if [[ "$sample" == "Ec-1010-PK" && -s "$output" ]]; then
        findings=$(awk 'END {print NR-1}' "$output")
        printf "%s\tALREADY_COMPLETED\t0\t%s\n" \
            "$sample" "$findings" >> "$summary"
        echo "Skipping $sample: pilot analysis already completed."
        continue
    fi

    if [[ ! -s "$fasta" ]]; then
        echo "Missing assembly: $fasta"
        printf "%s\tMISSING_ASSEMBLY\tNA\tNA\n" \
            "$sample" >> "$summary"
        continue
    fi

    echo "===================================="
    echo "Running AMRFinderPlus: $sample"
    echo "===================================="

    if amrfinder \
        --nucleotide "$fasta" \
        --organism Escherichia \
        --threads 2 \
        --name "$sample" \
        -o "$output" \
        2> "$logfile"; then

        findings=$(awk 'END {print NR-1}' "$output")

        printf "%s\tSUCCESS\t0\t%s\n" \
            "$sample" "$findings" >> "$summary"

        echo "Completed: $sample ($findings findings)"

    else
        exit_code=$?

        printf "%s\tFAILED\t%s\tNA\n" \
            "$sample" "$exit_code" >> "$summary"

        echo "FAILED: $sample (exit code $exit_code)"
    fi

done

echo
echo "===== FINAL AMRFINDERPLUS SUMMARY ====="
column -t -s $'\t' "$summary"
