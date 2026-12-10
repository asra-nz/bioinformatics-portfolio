#!/usr/bin/env bash

# Fetch BioSample records for the 54 Pakistani E. coli candidates

mkdir -p data/biosample_xml

success=0
failed=0

while IFS= read -r b; do
    f="data/biosample_xml/${b}.xml"
    tmp="${f}.tmp"

    # Skip an existing, apparently complete XML record
    if [ -s "$f" ] && grep -q '</DocumentSummarySet>' "$f"; then
        echo "Already downloaded: $b"
        ((success++))
        continue
    fi

    # Retry each BioSample download up to three times
    for attempt in 1 2 3; do
        esearch -db biosample -query "$b" 2>/dev/null </dev/null \
        | efetch -format docsum > "$tmp" 2>/dev/null

        if [ -s "$tmp" ] && grep -q '</DocumentSummarySet>' "$tmp"; then
            mv "$tmp" "$f"
            echo "Downloaded: $b"
            ((success++))
            break
        fi

        echo "Attempt $attempt failed: $b"
        sleep 2
    done

    # Count records that could not be downloaded
    if [ ! -s "$f" ] || ! grep -q '</DocumentSummarySet>' "$f"; then
        rm -f "$tmp"
        echo "FAILED: $b"
        ((failed++))
    fi

done < data/pk_biosample_ids.txt

echo "------------------------------"
echo "Successful records: $success"
echo "Failed records: $failed"
