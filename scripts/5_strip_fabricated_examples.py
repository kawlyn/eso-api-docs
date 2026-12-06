#!/usr/bin/env python3
"""Strip fabricated Lua examples from docs whose slice has no call sites.

For every function name in the failed list, check the slice file. If the slice
says "No direct Lua call sites found", replace the ## Example section (from the
heading to end of file) with the required plain-text placeholder and no lua fence.

Usage:
  python3 scripts/5_strip_fabricated_examples.py [--names-file PATH] [--dry-run]

Without --names-file, reads failing names from logs/failed.log.
"""

import argparse
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
DOCS_DIR = REPO_ROOT / "docs" / "api"
SLICES_DIR = REPO_ROOT / "slices"
DEFAULT_NAMES_FILE = REPO_ROOT / "logs" / "failed.log"

EXAMPLE_HEADING = "## Example"
PLACEHOLDER = "No examples found in call sites."
NO_CALL_SITES_MARKER = "No direct Lua call sites found"


def stripFabricatedExample(docPath: Path, slicePath: Path) -> bool:
    """Return True if the doc was modified."""
    if not slicePath.is_file():
        return False
    sliceText = slicePath.read_text(encoding="utf-8", errors="replace")
    if NO_CALL_SITES_MARKER not in sliceText:
        return False

    contentText = docPath.read_text(encoding="utf-8", errors="replace")
    headingIndex = contentText.find(EXAMPLE_HEADING)
    if headingIndex == -1:
        return False

    # Only strip if the example section actually contains a lua fence.
    exampleSection = contentText[headingIndex:]
    if "```lua" not in exampleSection:
        return False

    newContent = contentText[:headingIndex] + f"{EXAMPLE_HEADING}\n\n{PLACEHOLDER}\n"
    docPath.write_text(newContent, encoding="utf-8")
    return True


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Strip fabricated Lua examples from docs with no call sites."
    )
    parser.add_argument(
        "--names-file",
        type=Path,
        default=DEFAULT_NAMES_FILE,
        help="File with one failing function name per line (default: logs/failed.log)",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Report what would change without writing files",
    )
    args = parser.parse_args()

    if not args.names_file.is_file():
        print(f"Error: names file not found at {args.names_file}", file=sys.stderr)
        return 1

    names = [
        line.strip()
        for line in args.names_file.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]

    strippedCount = 0
    skippedCount = 0

    for functionName in names:
        docPath = DOCS_DIR / f"{functionName}.ai.md"
        slicePath = SLICES_DIR / f"{functionName}.txt"
        if not docPath.is_file():
            skippedCount += 1
            continue
        if args.dry_run:
            sliceText = slicePath.read_text(encoding="utf-8", errors="replace") if slicePath.is_file() else ""
            contentText = docPath.read_text(encoding="utf-8", errors="replace")
            if (NO_CALL_SITES_MARKER in sliceText
                    and EXAMPLE_HEADING in contentText
                    and "```lua" in contentText[contentText.find(EXAMPLE_HEADING):]):
                strippedCount += 1
        else:
            if stripFabricatedExample(docPath, slicePath):
                strippedCount += 1
            else:
                skippedCount += 1

    action = "Would strip" if args.dry_run else "Stripped"
    print(f"{action} fabricated examples: {strippedCount} docs modified, {skippedCount} skipped (no fabricated example found)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
