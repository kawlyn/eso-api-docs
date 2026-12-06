#!/usr/bin/env python3
"""Parse ESOUIDocumentation.txt and pair each function with real esoui call sites."""

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path
from typing import Dict, List, Optional, Tuple


# Matches standard ZOS dump lines such as:
# * GetGroupMemberAssignedRole(*string* _unitTag_)
# ** _Returns:_ *integer* _lfgRole_
FUNCTION_LINE_RE = re.compile(
    r"^\*\s+([A-Za-z0-9_]+)\((.*)\)\s*$"
)
RETURNS_LINE_RE = re.compile(
    r"^\*{2}\s+_Returns:_\s+(.*)$"
)
TYPED_PARAM_RE = re.compile(
    r"\*([^*]+)\*\s+_([^_]+)_"
)


def parseTypedFields(rawFieldText: str) -> List[Dict[str, str]]:
    """Extract typed parameter or return pairs from ZOS markup."""
    fields: List[Dict[str, str]] = []
    for fieldType, fieldName in TYPED_PARAM_RE.findall(rawFieldText):
        fields.append({
            "type": fieldType.strip(),
            "name": fieldName.strip(),
        })
    return fields


def inferCategory(functionName: str) -> str:
    """Assign a coarse API domain category from the function name."""
    lowerName = functionName.lower()
    if "group" in lowerName or "instance" in lowerName or "jump" in lowerName:
        return "Group & Instance"
    if "collectible" in lowerName:
        return "Collectibles"
    if "slot" in lowerName or "action" in lowerName:
        return "Action Bar & Quickslots"
    if "chat" in lowerName or "slash" in lowerName:
        return "Chat & Slash Commands"
    if "guild" in lowerName:
        return "Guilds"
    return "General"


def parseDocumentationDump(dumpPath: Path) -> List[Dict[str, object]]:
    """Parse global function signatures and returns from ESOUIDocumentation.txt."""
    entries: List[Dict[str, object]] = []
    currentEntry: Optional[Dict[str, object]] = None

    with dumpPath.open("r", encoding="utf-8", errors="replace") as handle:
        for rawLine in handle:
            lineText = rawLine.strip()
            funcMatch = FUNCTION_LINE_RE.match(lineText)
            if funcMatch:
                if currentEntry is not None:
                    entries.append(currentEntry)
                functionName = funcMatch.group(1)
                rawParams = funcMatch.group(2).strip()
                currentEntry = {
                    "name": functionName,
                    "category": inferCategory(functionName),
                    "rawSignature": lineText,
                    "parameters": parseTypedFields(rawParams),
                    "returns": [],
                }
                continue

            if currentEntry is not None:
                returnMatch = RETURNS_LINE_RE.match(lineText)
                if returnMatch:
                    currentEntry["returns"] = parseTypedFields(returnMatch.group(1))

    if currentEntry is not None:
        entries.append(currentEntry)

    return entries


def extractCallSites(
    functionName: str,
    esouiDir: Path,
    maxCallSites: int,
    contextLinesCount: int,
) -> List[str]:
    """Query esoui/esoui with ripgrep to collect real ZOS UI call sites."""
    if not esouiDir.exists():
        return []

    searchPattern = rf"\b{re.escape(functionName)}\s*\("
    rgCommand = [
        "rg",
        "--no-heading",
        "--line-number",
        "--glob",
        "*.lua",
        "-C",
        str(contextLinesCount),
        "-m",
        "1",
        searchPattern,
        str(esouiDir),
    ]

    result = subprocess.run(
        rgCommand,
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode not in (0, 1) or not result.stdout.strip():
        return []

    rawBlocks = result.stdout.strip().split("--\n")
    selectedBlocks: List[str] = []
    for blockText in rawBlocks[:maxCallSites]:
        cleanedBlock = blockText.replace(str(esouiDir) + "/", "")
        selectedBlocks.append(cleanedBlock.strip())
    return selectedBlocks


def buildSliceText(entry: Dict[str, object], callSites: List[str], apiVersion: str) -> str:
    """Assemble a deterministic plain-text prompt payload for a single function."""
    functionName = str(entry["name"])
    categoryName = str(entry["category"])
    rawSignature = str(entry["rawSignature"])
    parameters: List[Dict[str, str]] = entry["parameters"]  # type: ignore[assignment]
    returns: List[Dict[str, str]] = entry["returns"]  # type: ignore[assignment]

    lines = [
        f"FUNCTION: {functionName}",
        f"API_VERSION: {apiVersion}",
        f"CATEGORY: {categoryName}",
        "",
        "RAW_SIGNATURE:",
        rawSignature,
        "",
        "PARSED_PARAMETERS:",
    ]
    if parameters:
        for param in parameters:
            lines.append(f"- {param['name']} ({param['type']})")
    else:
        lines.append("- None")

    lines.append("")
    lines.append("PARSED_RETURNS:")
    if returns:
        for ret in returns:
            lines.append(f"- {ret['name']} ({ret['type']})")
    else:
        lines.append("- None")

    lines.append("")
    lines.append("ZOS_UI_CALL_SITES:")
    if callSites:
        for indexNum, blockText in enumerate(callSites, start=1):
            lines.append(f"--- Call Site {indexNum} ---")
            lines.append(blockText)
    else:
        lines.append("No direct Lua call sites found in esoui/esoui.")

    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Slice ESOUIDocumentation.txt and attach esoui/esoui ripgrep call sites."
    )
    parser.add_argument(
        "--dump",
        type=Path,
        default=Path("sources/ESOUIDocumentation.txt"),
        help="Path to ESOUIDocumentation.txt",
    )
    parser.add_argument(
        "--esoui-dir",
        type=Path,
        default=Path("sources/esoui"),
        help="Path to local esoui/esoui clone",
    )
    parser.add_argument(
        "--out-dir",
        type=Path,
        default=Path("slices"),
        help="Directory for generated .txt slices and manifest.json",
    )
    parser.add_argument(
        "--prefixes",
        type=str,
        default="",
        help="Comma-separated function name prefixes to include (empty = all)",
    )
    parser.add_argument(
        "--api-version",
        type=str,
        default="101051",
        help="Target ESO API version string",
    )
    parser.add_argument(
        "--max-call-sites",
        type=int,
        default=3,
        help="Maximum ripgrep call site blocks per function",
    )
    parser.add_argument(
        "--max-functions",
        type=int,
        default=0,
        help="Cap the number of sliced functions (0 = no cap, dump order)",
    )
    parser.add_argument(
        "--context-lines",
        type=int,
        default=4,
        help="Context lines before and after each ripgrep match",
    )
    args = parser.parse_args()

    if not args.dump.is_file():
        print(f"Error: API dump not found at {args.dump}", file=sys.stderr)
        return 1

    prefixTuple: Tuple[str, ...] = tuple(
        item.strip() for item in args.prefixes.split(",") if item.strip()
    )

    allEntries = parseDocumentationDump(args.dump)
    filteredEntries = [
        entry for entry in allEntries
        if not prefixTuple or str(entry["name"]).startswith(prefixTuple)
    ]
    if args.max_functions > 0:
        filteredEntries = filteredEntries[: args.max_functions]

    args.out_dir.mkdir(parents=True, exist_ok=True)
    manifestMap: Dict[str, Dict[str, object]] = {}

    for entry in filteredEntries:
        functionName = str(entry["name"])
        callSites = extractCallSites(
            functionName=functionName,
            esouiDir=args.esoui_dir,
            maxCallSites=args.max_call_sites,
            contextLinesCount=args.context_lines,
        )
        sliceBody = buildSliceText(entry, callSites, args.api_version)
        sliceFilePath = args.out_dir / f"{functionName}.txt"
        sliceFilePath.write_text(sliceBody, encoding="utf-8")

        manifestMap[functionName] = {
            "name": functionName,
            "category": entry["category"],
            "apiVersion": args.api_version,
            "rawSignature": entry["rawSignature"],
            "parameters": entry["parameters"],
            "returns": entry["returns"],
            "callSiteCount": len(callSites),
            "sliceFile": str(sliceFilePath),
        }

    manifestPath = args.out_dir / "manifest.json"
    manifestPath.write_text(json.dumps(manifestMap, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {len(manifestMap)} slices and manifest to {args.out_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
