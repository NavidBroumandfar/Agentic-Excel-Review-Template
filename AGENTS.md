# Repository Working Notes

## Scope

This is a public template for an assistive Excel review pipeline. Keep examples generic and synthetic. Do not add real spreadsheets, client-specific SOPs, private paths, or internal business process details.

## Useful Commands

```bash
python scripts/create_sample_workbook.py
python -m unittest discover -s tests
python -m compileall -q src app scripts Agentic_Excel_Review_Demo.py
python scripts/sanitize_scan.py
python -c "from src.excel.excel_reader import read_review_sheet; from src.utils.config_loader import load_config; df, profile = read_review_sheet(load_config()); print(profile)"
streamlit run src/ui/excel_review_app.py
```

## Dependency Groups

- Use `requirements-core.txt` for Excel reader/writer, config, tests, and local LM Studio client work.
- Use `requirements-ui.txt` together with core for Streamlit and visual demo work.
- Use `requirements-rag.txt` only when working on SOP indexing/vector retrieval.
- Use `requirements.txt` for the full demo stack.

## Public-Repo Guardrails

- Keep `data/Sample_Review_Workbook.xlsx` synthetic and safe to publish.
- Generated logs, outputs, embeddings, caches, and personal notebooks should stay ignored.
- Do not install packages at runtime from demo scripts; update `requirements.txt` instead.
- Be precise about safety claims: reader and UI paths are read-only, while writer paths create backups and add new AI output sheets or files.
- Treat LM Studio and RAG as optional runtime integrations. The repository should still explain and test core behavior when no local model is running.
