#!/usr/bin/env fish
# Fetch or update the esoui/esoui mirror and verify ESOUIDocumentation.txt.

set -l scriptDir (status dirname)
set -l repoRoot (realpath "$scriptDir/..")
set -l sourcesDir "$repoRoot/sources"
set -l esouiDir "$sourcesDir/esoui"
set -l apiDumpFile "$sourcesDir/ESOUIDocumentation.txt"
set -l esouiRepoUrl "https://github.com/esoui/esoui.git"

mkdir -p "$sourcesDir"

# Clone or fast-forward the community mirror of ZOS base-game UI files.
if test -d "$esouiDir/.git"
    echo "Updating existing esoui mirror in $esouiDir..."
    git -C "$esouiDir" pull --ff-only
else
    echo "Cloning $esouiRepoUrl into $esouiDir..."
    git clone --depth 1 "$esouiRepoUrl" "$esouiDir"
end

# Check if the API dump already exists in sources/ or inside the mirrored repo.
if not test -s "$apiDumpFile"
    set -l repoDumpCandidate (find "$esouiDir" -maxdepth 3 -iname "ESOUIDocumentation.txt" | head -n 1)
    if test -n "$repoDumpCandidate"
        cp "$repoDumpCandidate" "$apiDumpFile"
        echo "Copied ESOUIDocumentation.txt from $repoDumpCandidate"
    else
        echo "Notice: sources/ESOUIDocumentation.txt not found."
        echo "Download the API 101051 ESOUIDocumentation.txt from ESOUI Forums and place it at:"
        echo "  $apiDumpFile"
        exit 1
    end
end

echo "Sources ready: $esouiDir and $apiDumpFile"
