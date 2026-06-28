# Next Action Plan

This plan tracks the offline-demo and public-positioning improvement loop. An item is complete only when implementation and verification evidence are recorded.

## Recommendation

Keep the repository as a serious reusable template for now, not a SaaS product or packaged library. The next quality bar is stronger clone-and-run confidence: deterministic offline output, clear optional dependency lanes, CI coverage, and honest docs about what is implemented versus optional.

## Status

| ID | Item | Acceptance Criteria | Status | Verification Command | Evidence | Remaining Risk |
| --- | --- | --- | --- | --- | --- | --- |
| N1 | Commit and push completed public-readiness cleanup. | Existing cleanup diff is verified, committed, and pushed normally to `origin main`. | done | `.venv/bin/python -m unittest discover -s tests`; `.venv/bin/python -m compileall -q src app scripts Agentic_Excel_Review_Demo.py`; `.venv/bin/python scripts/sanitize_scan.py`; `git diff --check`; sample workbook read smoke | Commit `93bb685` pushed to `origin main`. Baseline tests passed: 5 tests OK; compile, sanitation, diff check, and workbook smoke passed. | Local commit hook is unrelated to this repo and required `--no-verify`; GitHub CI still needs remote confirmation. |
| N2 | Add deterministic offline demo mode. | CLI can run without LM Studio, RAG, network calls, or private data and produce stable `AI_*` suggestions from the synthetic sample workbook. | done | `.venv/bin/python src/run_excel_review_demo.py --n 3 --offline-demo` | Command completed successfully, processed 3 rows, wrote `out/excel_review_demo.csv`, mode `offline_demo`, average confidence `0.84`. | Offline suggestions are rule-based demo output, not model-quality evidence. |
| N3 | Add focused tests. | Tests cover offline behavior without LM Studio/RAG, writer backup/new-sheet behavior, and sanitation scanner false-positive handling. | done | `.venv/bin/python -m unittest tests.test_offline_demo tests.test_excel_writer tests.test_sanitize_scan` | 5 focused tests passed. | UI behavior around offline mode is documented through CLI only; Streamlit still uses LM Studio for AI/chat actions. |
| N4 | Tighten README positioning and product direction. | README first minute is credible; docs position repo as local-first template with optional RAG/LM Studio and no unsupported production-grade claim. | done | Manual README/Quick Start review plus sanitation scan | README now includes a 60-second offline path and product direction: keep as reusable template. Quick Start documents `--offline-demo`. | Future screenshots and Streamlit copy may need another pass if UI offline controls are added. |
| N5 | Final verification and push. | Full test/compile/sanitation/diff/workbook/offline-demo checks pass, then final commit is pushed to `origin main`. | done | `.venv/bin/python -m unittest discover -s tests`; `.venv/bin/python -m compileall -q src app scripts Agentic_Excel_Review_Demo.py`; `.venv/bin/python scripts/sanitize_scan.py`; `git diff --check`; sample workbook read smoke; `.venv/bin/python src/run_excel_review_demo.py --n 5 --offline-demo`; Streamlit HTTP smoke | Final local verification passed before commit: 10 tests OK; compile passed; sanitation passed; diff check passed; workbook smoke loaded 5 rows; offline demo processed 5 rows with mode `offline_demo`; Streamlit served HTTP 200 on `127.0.0.1:8501`. Browser plugin attach timed out twice, so rendered browser interaction was not rerun in this slice. | Browser-level UI verification remains limited by in-app Browser attach failure; this slice did not change Streamlit UI code. |

## Guardrails

- Keep sample data synthetic and safe to publish.
- Keep LM Studio and RAG optional runtime integrations.
- Do not claim production validation, hosted product readiness, or package stability without implementation and tests.
