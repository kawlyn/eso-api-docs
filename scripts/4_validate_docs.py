#!/usr/bin/env python3
"""Validate generated ESO .ai.md files against slices/manifest.json."""

import argparse
import json
import sys
import tomllib
from pathlib import Path
from typing import Dict, List


def validateSingleDoc(
    docPath: Path, expectedEntry: Dict[str, object], slicePath: Path
) -> List[str]:
    """Check TOML frontmatter, structure, signature fidelity, and example grounding."""
    errors: List[str] = []
    contentText = docPath.read_text(encoding="utf-8", errors="replace")

    if "<think>" in contentText or "</think>" in contentText:
        errors.append("contains leaked <think> tag")

    if not contentText.startswith("+++\n"):
        errors.append("missing opening +++ TOML frontmatter at byte 0")
        return errors

    closingIndex = contentText.find("\n+++\n", 4)
    if closingIndex == -1:
        errors.append("missing closing +++ TOML frontmatter delimiter")
        return errors

    frontmatterText = contentText[4:closingIndex]
    bodyText = contentText[closingIndex + 5:]

    try:
        parsedMeta = tomllib.loads(frontmatterText)
    except tomllib.TOMLDecodeError as exc:
        errors.append(f"invalid TOML frontmatter: {exc}")
        return errors

    expectedName = str(expectedEntry["name"])
    if parsedMeta.get("title") != expectedName:
        errors.append(f"frontmatter title mismatch: expected {expectedName!r}")

    for requiredHeading in ("## Signature", "## Parameters", "## Returns", "## Example"):
        if requiredHeading not in bodyText:
            errors.append(f"missing section {requiredHeading}")

    if "```lua" not in bodyText:
        errors.append("missing Lua code fence")

    # Verify every parsed parameter name appears in the document.
    for param in expectedEntry.get("parameters", []):  # type: ignore[union-attr]
        paramName = str(param["name"])
        if paramName not in bodyText:
            errors.append(f"missing parameter {paramName!r} from signature")

    # Verify every parsed return name appears in the document.
    for ret in expectedEntry.get("returns", []):  # type: ignore[union-attr]
        returnName = str(ret["name"])
        if returnName not in bodyText:
            errors.append(f"missing return value {returnName!r} from signature")

    # Grounding check: a slice with no call sites must not yield a fabricated Lua example.
    if slicePath.is_file():
        sliceText = slicePath.read_text(encoding="utf-8", errors="replace")
        if "No direct Lua call sites found" in sliceText:
            exampleStart = bodyText.find("## Example")
            if exampleStart != -1:
                exampleEnd = bodyText.find("\n## ", exampleStart + 1)
                exampleSection = bodyText[
                    exampleStart : exampleEnd if exampleEnd != -1 else len(bodyText)
                ]
                if "```lua" in exampleSection:
                    errors.append("fabricated Lua example despite no call sites in slice")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Validate generated ESO API .ai.md files against manifest.json."
    )
    parser.add_argument(
        "--manifest",
        type=Path,
        default=Path("slices/manifest.json"),
        help="Path to slices/manifest.json",
    )
    parser.add_argument(
        "--docs-dir",
        type=Path,
        default=Path("docs"),
        help="Directory containing generated .ai.md files",
    )
    parser.add_argument(
        "--failed-log",
        type=Path,
        default=Path("logs/failed.log"),
        help="Path to write failed function names for retry",
    )
    args = parser.parse_args()

    if not args.manifest.is_file():
        print(f"Error: manifest not found at {args.manifest}", file=sys.stderr)
        return 1

    manifestData: Dict[str, Dict[str, object]] = json.loads(
        args.manifest.read_text(encoding="utf-8")
    )
    docFiles = sorted(args.docs_dir.glob("*.ai.md"))
    if not docFiles:
        print(f"Error: no .ai.md files found in {args.docs_dir}", file=sys.stderr)
        return 1

    passedCount = 0
    failedNames: List[str] = []

    for docPath in docFiles:
        functionName = docPath.name.removesuffix(".ai.md")
        expectedEntry = manifestData.get(functionName)
        if expectedEntry is None:
            print(f"[WARN] {docPath.name}: not listed in manifest.json")
            continue

        slicePath = args.manifest.parent / f"{functionName}.txt"
        docErrors = validateSingleDoc(docPath, expectedEntry, slicePath)
        if docErrors:
            failedNames.append(functionName)
            print(f"[FAIL] {functionName}: {'; '.join(docErrors)}")
        else:
            passedCount += 1

    if failedNames:
        args.failed_log.parent.mkdir(parents=True, exist_ok=True)
        args.failed_log.write_text("\n".join(failedNames) + "\n", encoding="utf-8")

    print(f"Validation summary: passed={passedCount} failed={len(failedNames)}")
    return 1 if failedNames else 0


if __name__ == "__main__":
    raise SystemExit(main())
