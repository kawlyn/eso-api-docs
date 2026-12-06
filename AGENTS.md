# AGENTS.md — eso-doc-pipeline

## Project Purpose
Build an automated, deterministic documentation pipeline for The Elder Scrolls Online (ESO) Lua API (target API `101051`). The pipeline pairs ZOS's unannotated `ESOUIDocumentation.txt` dump with real production call sites from `github.com/esoui/esoui`, then synthesizes grounded `.ai.md` reference pages using a stateless local LLM loop (`aichat` -> Lemonade -> `GLM-4.7-Flash`).

## Architecture Overview
1. **Deterministic Ingestion (`scripts/1_fetch_sources.fish`):** Mirrors `esoui/esoui` and locates `ESOUIDocumentation.txt`.
2. **Deterministic Slicing (`scripts/2_build_slices.py`):** Parses function signatures and uses `ripgrep` (`rg`) to extract 2-3 real ZOS UI call sites per function into `slices/<FunctionName>.txt` and `slices/manifest.json`.
3. **Stateless Synthesis (`scripts/3_run_batch.fish`):** Loops over slices, pipes each slice into `aichat -r eso-doc` (no `-s` session flag), strips any `<think>...</think>` blocks before the opening `+++` TOML frontmatter, and writes `docs/<FunctionName>.ai.md`.
4. **Programmatic Validation (`scripts/4_validate_docs.py`):** Verifies TOML `+++` frontmatter, zero `<think>` leaks, valid Lua code fences, and exact parameter/return name coverage against `slices/manifest.json`.

## Target Environment & Stack
- **Shell:** Fish shell (`fish`) for all scripts and interactive commands.
- **Python:** Python 3.11+ (standard library only; no external `pip` dependencies required).
- **Search:** `ripgrep` (`rg`) for call-site extraction.
- **LLM Gateway:** Lemonade OpenAI-compatible server at `http://localhost:13305/v1` (MCP at `http://localhost:13305/mcp`) serving `GLM-4.7-Flash`.
- **LLM CLI:** `aichat` using role `roles/eso-doc.md`.

## Directory Layout
- `bin/` — Vetted, executable entrypoints (`bin/eso-doc-run`) ready for manual symlinking into `~/.local/bin`.
- `config/` — Reference configuration snippets (`aichat-lemonade-snippet.yaml`).
- `roles/` — `aichat` role prompt (`eso-doc.md`).
- `scripts/` — Sequential pipeline scripts (`1_fetch_sources.fish` through `4_validate_docs.py`).
- `sources/` — Local `esoui/esoui` mirror and `ESOUIDocumentation.txt` (gitignored).
- `slices/` — Generated per-function prompt payloads and `manifest.json` (gitignored).
- `docs/` — Generated `<FunctionName>.ai.md` reference pages.
- `logs/` — Batch execution logs and `failed.log` retry queue (gitignored).

## Coding Standards
- Write all shell scripts in **Fish shell** syntax (`set -l`, `test`, `string match`).
- Name internal variables, parameters, and helper functions in descriptive `camelCase` with explicit unit suffixes on numeric values (for example, `timeoutSec`, `maxCallSites`, `pilotLimitCount`).
- Unpack positional arrays (`$argv[1]`) into named `camelCase` variables immediately before logic blocks.
- Write comments in **Simplified Technical English (STE100)**: plain, active-voice, single-idea sentences explaining *why* a step exists.
- Output documentation filenames using `<FunctionName>.ai.md` with TOML `+++` frontmatter.

## LLM Guardrails for GLM-4.7-Flash
- Cap context length (`num_ctx` / `max_input_tokens`) at `4096` to `8192` to keep KV cache flat on 16GB VRAM + 32GB RAM.
- Set `repeat_penalty = 1.0` in Lemonade / model preset so Markdown tables and Lua fences do not loop.
- Always strip `<think>...</think>` reasoning blocks before the opening `+++` delimiter in post-processing.

## Verification Commands
Run these checks after modifying scripts:
- `fish -n scripts/1_fetch_sources.fish scripts/3_run_batch.fish bin/eso-doc-run`
- `python3 -m py_compile scripts/2_build_slices.py scripts/4_validate_docs.py`

## Boundary Rules
- Keep all file edits inside this repository root.
- Do not modify files in `~/.local/bin`, `~/.config/fish`, or system directories directly; place finished entrypoints in `bin/` so the human operator can symlink them manually.
- Exception for `aichat` role setup: only copy `roles/eso-doc.md` to `~/.config/aichat/roles/eso-doc.md` if explicitly executing Milestone 2 of `PLAN.md` (otherwise pass `AICHAT_ROLES_DIR=$PWD/roles`).
- **Never skip the Milestone 5 pilot gate.** Do not launch a full-scale batch until a 10-function pilot passes `scripts/4_validate_docs.py` with zero errors.
