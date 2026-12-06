#!/usr/bin/env python3
"""Strip think tags and preamble; keep only content from the opening +++ frontmatter.

Exit codes: 0 = cleaned output written; 3 = no +++ frontmatter found.
Usage: clean_doc.py <rawFile> <outFile>
"""
import re
import sys
from pathlib import Path

rawText = Path(sys.argv[1]).read_text(encoding="utf-8", errors="replace")
cleanedText = re.sub(r"<think>.*?</think>", "", rawText, flags=re.DOTALL).strip()
frontmatterIndex = cleanedText.find("+++")
if frontmatterIndex == -1:
    sys.exit(3)
cleanedText = cleanedText[frontmatterIndex:]
cleanedText = re.sub(r"^```(?:markdown|md)?\s*", "", cleanedText)
cleanedText = re.sub(r"\s*```\s*$", "", cleanedText)
Path(sys.argv[2]).write_text(cleanedText.strip() + "\n", encoding="utf-8")
