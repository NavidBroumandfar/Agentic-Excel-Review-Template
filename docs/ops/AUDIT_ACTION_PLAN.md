# Audit Action Plan

This plan tracks the public-repo audit follow-up loop. Each item is complete only when the implementation and verification evidence are recorded here.

## Status Legend

- `pending`: not started
- `in_progress`: actively being changed
- `done`: implemented and verified
- `blocked`: cannot be completed without a missing dependency, external tool, or user decision

## Recommendations

| ID | Recommendation | Acceptance Criteria | Status | Verification Command | Evidence | Remaining Risk |
| --- | --- | --- | --- | --- | --- | --- |
| A1 | Split dependencies into reader/UI/RAG/dev groups or document a clear dependency strategy. | Dependency files distinguish core Excel reader/runtime, UI, RAG/vector, and dev/test needs; README quick start explains which install path to use. | done | `python -m unittest discover -s tests` | Added `requirements-core.txt`, `requirements-ui.txt`, `requirements-rag.txt`, `requirements-dev.txt`; `requirements.txt` is now the full aggregate. README, Quick Start, UI README, and AGENTS document the groups. Tests passed: 5 tests OK. | Full install still includes optional heavy RAG packages by design. |
| A2 | Add CI for tests, compile checks, and sanitation grep. | GitHub Actions workflow runs unit tests, Python compile checks, sample workbook generation/read smoke, and public-readiness sanitation scan. | done | `python -m unittest discover -s tests`; `python -m compileall -q src app scripts Agentic_Excel_Review_Demo.py`; `python scripts/sanitize_scan.py` | Added `.github/workflows/ci.yml` with core dependency install, sample workbook generation, unit tests, compile check, workbook smoke read, and sanitation scan. All local equivalents passed. | GitHub-hosted CI has not run because no commit/push was requested. |
| A3 | Make LM Studio/RAG optional at import time so the UI can load without heavy vector dependencies. | UI imports do not require ChromaDB, FAISS, SentenceTransformers, PDF/DOCX parsers, or embeddings; RAG degrades cleanly when optional packages are missing. | done | `python -c "import src.ai.review_assistant; import src.utils.lmstudio_chat; import src.ai.orchestrator"` | `ReviewAssistant`, `lmstudio_chat`, and orchestrator now lazy-load RAG; LM Studio `requests` imports are runtime-only. Added `tests/test_optional_rag_imports.py`; import smoke passed. | Streamlit itself is still required to launch the UI. |
| A4 | Replace old sync/fix-history markdown with a clean public `CHANGELOG.md` or archive strategy. | Root sync/fix notes are removed from the public first impression or replaced by a concise public changelog; README points to the changelog if relevant. | done | `git status --short`; `python scripts/sanitize_scan.py` | Replaced `STREAMLIT_UI_SYNC.md`, `BILINGUAL_UI_UPDATE.md`, and `TAB_PERSISTENCE_FIX.md` with public `CHANGELOG.md`. README docs list now points to the changelog. Sanitation scan passed. | Historical deleted docs still exist in git history unless history is rewritten with approval. |
| A5 | Add UI screenshots or a short visual demo once the app can run cleanly. | A current UI screenshot or blocked status is recorded; README references it only if it exists and is suitable for public use. | done | `streamlit run src/ui/excel_review_app.py --server.headless true --server.address 127.0.0.1 --server.port 8501` plus browser QA | Streamlit 1.52.2 launched at `http://127.0.0.1:8501`; browser check found title/content present and zero console warnings/errors. Chat tab interaction changed URL to `?tab=1` and rendered chat content. Added `docs/assets/ui-overview.png` and `docs/assets/ui-overview-mobile.png`; README references both. Replaced deprecated Streamlit `use_container_width` calls with `width="stretch"` and relaunched cleanly. | Only Overview and Chat smoke flows were tested; deeper AI analysis still depends on LM Studio. |
| A6 | Keep checking that no legacy/private brand or private/internal residue appears. | Current worktree scan and history scan find no legacy brand traces; secret/private path scan finds no unsuitable tracked content. | done | `python scripts/sanitize_scan.py`; current legacy-brand search; git history legacy-brand search; private-path/token-format search | Sanitation scanner passed. Current text scan had no legacy-brand matches. Git log and full-history grep had no legacy-brand matches. Private-path/token-format search had no matches after excluding the scanner's own pattern definitions. | No history rewrite needed based on current evidence. |

## Loop Notes

- Do not commit, push, rewrite history, or make destructive changes without explicit approval.
- Preserve user work and keep changes scoped to the action items above.
- Update this file after every coherent implementation slice with verification evidence.
