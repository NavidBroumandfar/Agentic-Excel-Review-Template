# Changelog

All notable public-facing changes to this template are summarized here.

## Unreleased

- Split dependency manifests into core, UI, RAG, and dev groups.
- Added CI/public-readiness checks for tests, Python compilation, sample workbook smoke testing, and sanitation scanning.
- Made RAG/vector dependencies optional at import time so core and UI modules can load without the full SOP retrieval stack.
- Added focused regression tests for config loading, Excel header detection, and optional RAG imports.
- Published a synthetic sample workbook and documented how to regenerate it.
- Added repository working notes for future maintenance and public-repo guardrails.

## 2025-12-02

- Added the Streamlit UI with Overview, Chat, Presentation, and Pitch views.
- Added bilingual English/French interface text with English as the default language.
- Added tab persistence so language changes keep the current UI section selected.
- Added UI launch scripts for Windows and Unix-like environments.
- Generalized UI text and prompts for reusable Excel review workflows.

## Earlier

- Added the safe Excel reader, AI review assistant, safe writer, JSONL logging, taxonomy manager, SOP indexer, model card generator, correction tracker, publication helper, and orchestrator modules.
- Added LM Studio integration for local LLM inference.
- Added compliance-oriented conventions for assistive mode, `AI_` output columns, backups, and traceability.
