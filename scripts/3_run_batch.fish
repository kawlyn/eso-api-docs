#!/usr/bin/env fish
# Run a stateless aichat synthesis loop over slices/*.txt with resume and think-tag stripping.

set -l scriptDir (status dirname)
set -l repoRoot (realpath "$scriptDir/..")
set -l slicesDir "$repoRoot/slices"
set -l docsDir "$repoRoot/docs"
set -l rolesDir "$repoRoot/roles"
set -l logsDir "$repoRoot/logs"
# All logs use DDD-dd-MMM-yyyy.<operation>.log and rotate daily (new file each day, never deleted).
set -l dayStamp (date +%j-%d-%b-%Y)
set -l runLogFile "$logsDir/$dayStamp.batch.log"
set -l failedLogFile "$logsDir/$dayStamp.failed.log"
set -l tier2LogFile "$logsDir/$dayStamp.tier2-escalation.log"
set -l tier2FailedLogFile "$logsDir/$dayStamp.tier2-failed.log"
set -l usageLogFile "$logsDir/$dayStamp.usage.log"

set -l limitCount 0
set -l retryFailedOnly false
set -l tier2Only false
set -l roleName "eso-doc"
set -l maxDurationMinutes 0
set -l maxItemMinutes 0
set -l retryCount 0
set -l retryDelaySec 0
set -l delaySec 0

# Parse optional CLI flags.
set -l argIndex 1
set -l argCount (count $argv)
while test $argIndex -le $argCount
    set -l currentArg $argv[$argIndex]
    switch $currentArg
        case "--limit"
            set argIndex (math $argIndex + 1)
            set limitCount $argv[$argIndex]
        case "--retry-failed"
            set retryFailedOnly true
        case "--tier2"
            set tier2Only true
        case "--max-duration-min"
            set argIndex (math $argIndex + 1)
            set maxDurationMinutes $argv[$argIndex]
        case "--max-item-min"
            set argIndex (math $argIndex + 1)
            set maxItemMinutes $argv[$argIndex]
        case "--role"
            set argIndex (math $argIndex + 1)
            set roleName $argv[$argIndex]
        case "--retry-count"
            set argIndex (math $argIndex + 1)
            set retryCount $argv[$argIndex]
        case "--retry-delay-sec"
            set argIndex (math $argIndex + 1)
            set retryDelaySec $argv[$argIndex]
        case "--delay-sec"
            set argIndex (math $argIndex + 1)
            set delaySec $argv[$argIndex]
        case "*"
            echo "Unknown argument: $currentArg" >&2
            echo "Usage: scripts/3_run_batch.fish [--limit N] [--retry-failed] [--max-duration-min N] [--max-item-min N] [--role NAME] [--retry-count N] [--retry-delay-sec N] [--delay-sec N]" >&2
            exit 1
    end
    set argIndex (math $argIndex + 1)
end

mkdir -p "$docsDir" "$logsDir"

# Each run appends to the day's batch log: DDD-dd-MMM-yyyy.batch.log (rotated daily, never deleted).
# Global so the runLogLine function can see it.
set -g runLogFile "$runLogFile"
# Per-item usage tracking: one line per synthesized function in DDD-dd-MMM-yyyy.usage.log.
set -g usageLogFile "$usageLogFile"
function usageLogLine
    # $argv: role, item, seconds, inputChars, outputChars
    set -l estIn (math "round($argv[4] / 4)")
    set -l estOut (math "round($argv[5] / 4)")
    echo (date +%Y-%m-%dT%H:%M:%S)" role=$argv[1] item=$argv[2] seconds=$argv[3] inputChars=$argv[4] outputChars=$argv[5] estInputTokens=$estIn estOutputTokens=$estOut" >> $usageLogFile
end
function runLogLine
    set -l stamp (date +%Y-%m-%dT%H:%M:%S)
    set -l line $stamp $argv
    echo $line
    echo $line >> $runLogFile
end

# Build the list of slice files to process.
set -l targetSlices
# Declared before the if/else so the append site below can always see it (fish block scoping).
set -l activeFailedLogFile ""
if test "$tier2Only" = "true"
    # Tier 2: run the escalation list. Failures here go to the tier2-failed log, not back into the main queue.
    if not test -s "$tier2LogFile"
        echo "No tier-2 slices recorded in $tier2LogFile."
        exit 0
    end
    for failedName in (cat "$tier2LogFile" | sort -u)
        set -l candidateSlice "$slicesDir/$failedName.txt"
        if test -f "$candidateSlice"
            set -a targetSlices "$candidateSlice"
        end
    end
    set activeFailedLogFile "$tier2FailedLogFile"
else if test "$retryFailedOnly" = "true"
    if not test -s "$failedLogFile"
        echo "No failed slices recorded in $failedLogFile."
        exit 0
    end
    for failedName in (cat "$failedLogFile" | sort -u)
        set -l candidateSlice "$slicesDir/$failedName.txt"
        if test -f "$candidateSlice"
            set -a targetSlices "$candidateSlice"
        end
    end
    # Failed queue is append-only; never truncated. Existing valid docs are skipped below.
    set activeFailedLogFile "$failedLogFile"
else
    set targetSlices $slicesDir/*.txt
    set activeFailedLogFile "$failedLogFile"
end

set -l processedCount 0
set -l skippedCount 0
set -l failedCount 0
set -l startTimeSec (date +%s)

for sliceFilePath in $targetSlices
    if not test -f "$sliceFilePath"
        continue
    end

    if test $limitCount -gt 0; and test $processedCount -ge $limitCount
        runLogLine "Reached batch limit of $limitCount functions."
        break
    end

    # Stop the run after the time budget so overnight runs end on their own.
    if test $maxDurationMinutes -gt 0
        set -l nowTimeSec (date +%s)
        set -l elapsedMinutes (math "($nowTimeSec - $startTimeSec) / 60")
        if test $elapsedMinutes -ge $maxDurationMinutes
            runLogLine "Reached time budget of $maxDurationMinutes minutes. Stopping; re-run to resume."
            break
        end
    end

    set -l functionName (basename "$sliceFilePath" .txt)
    set -l outputFilePath "$docsDir/$functionName.ai.md"
    set -l tempRawFile "$logsDir/$functionName.raw.tmp"

    # Skip files that already exist so interrupted runs resume cleanly.
    if test -s "$outputFilePath"; and test "$retryFailedOnly" = "false"; and test "$tier2Only" = "false"
        set skippedCount (math $skippedCount + 1)
        continue
    end

    runLogLine "Synthesizing $functionName..."
    set -l itemStartSec (date +%s)
    set -l inputChars (wc -c < "$sliceFilePath" | string trim)
    # Cap each item with coreutils timeout so a wedged generation cannot stall the batch.
    set -l aichatCmd env AICHAT_ROLES_DIR="$rolesDir" GEMINI_API_KEY="$GEMINI_API_KEY" aichat -r "$roleName"
    if test $maxItemMinutes -gt 0
        set -l itemTimeoutSec (math "$maxItemMinutes * 60")
        set aichatCmd timeout -k 60 $itemTimeoutSec $aichatCmd
    end
    set -l itemStatus 1
    set -l attemptIndex 0
    set -l maxAttempts (math $retryCount + 1)
    while test $attemptIndex -lt $maxAttempts
        $aichatCmd < "$sliceFilePath" > "$tempRawFile"
        set itemStatus $status
        if test $itemStatus -eq 0; and test -s "$tempRawFile"
            break
        end
        set attemptIndex (math $attemptIndex + 1)
        if test $attemptIndex -lt $maxAttempts; and test $retryDelaySec -gt 0
            runLogLine "Retry $attemptIndex of $retryCount for $functionName after $retryDelaySec seconds"
            sleep $retryDelaySec
        end
    end
    if test $itemStatus -eq 0
        # Strip any <think>...</think> preamble before the opening TOML +++ delimiter.
        python3 "$scriptDir/clean_doc.py" "$tempRawFile" "$outputFilePath"
        set -l cleanStatus $status
        if test $cleanStatus -ne 0
            runLogLine "Failed (no +++ frontmatter in model output): $functionName" >&2
            echo "$functionName" >> "$activeFailedLogFile"
            rm -f "$tempRawFile" "$outputFilePath"
            set failedCount (math $failedCount + 1)
        else
            rm -f "$tempRawFile"
            set processedCount (math $processedCount + 1)
            set -l itemElapsedSec (math (date +%s) - $itemStartSec)
            set -l outputChars (wc -c < "$outputFilePath" | string trim)
            usageLogLine "$roleName" "$functionName" "$itemElapsedSec" "$inputChars" "$outputChars"
            runLogLine "Done $functionName in $itemElapsedSec"s
            # Pace requests so hosted rate-limited endpoints are not hammered.
            if test $delaySec -gt 0
                sleep $delaySec
            end
        end
    else
        if test $itemStatus -eq 124
            runLogLine "Skipped (exceeded $maxItemMinutes min per-item limit): $functionName"
        else
            runLogLine "Failed: $functionName" >&2
        end
        echo "$functionName" >> "$activeFailedLogFile"
        rm -f "$tempRawFile"
        set failedCount (math $failedCount + 1)
    end
end

runLogLine "Batch complete: processed=$processedCount skipped=$skippedCount failed=$failedCount"
