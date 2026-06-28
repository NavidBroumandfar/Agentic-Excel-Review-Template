# Agentic Excel Review Template - Project Structure

## Overview
This project implements a modular AI automation system for Excel-based review processes. The system operates in assistive mode only, ensuring no modification of validated Excel cells or macros.

## Directory Structure
```
Agentic_Excel_Review_Template/
├── src/
│   ├── ai/
│   │   ├── review_assistant.py    # M2: RAG + local LLM inference
│   │   ├── correction_tracker.py  # M8: AI vs human comparison
│   │   ├── publication_agent.py   # M9: publication draft generation
│   │   └── orchestrator.py        # M10: pipeline orchestration
│   ├── excel/
│   │   ├── excel_reader.py        # M1: Excel reader and sheet profiler
│   │   └── excel_writer.py        # M3: backup + new-sheet AI output writer
│   ├── logging/
│   │   └── log_manager.py         # M4: JSONL metrics aggregation
│   ├── compliance/
│   │   └── model_card_generator.py # M7: model card output
│   ├── ui/
│   │   └── excel_review_app.py    # M11: Streamlit UI for Excel Review
│   └── utils/
│       ├── config_loader.py        # Configuration management
│       ├── taxonomy_manager.py     # M5: reason taxonomy management
│       ├── sop_indexer.py          # M6: SOP document indexing
│       └── lmstudio_chat.py       # LM Studio integration
├── docs/
│   └── Project_Structure.md        # This file
├── data/                           # Input data directory
│   └── Sample_Review_Workbook.xlsx # Sample workbook (read-only)
├── out/                           # Output directory for AI artifacts
├── config.json                    # Configuration file
├── requirements.txt               # Python dependencies
└── README.md                      # Project documentation
```

## Modules

### Module 1 (M1) - Excel Reader
- **Purpose**: Safe, read-only Excel reader for review workbooks
- **Key Components**:
  - `src/excel/excel_reader.py`: Main reader with header detection and data profiling
  - `src/utils/config_loader.py`: Configuration management with env overrides
- **Outputs**:
  - Structured sheet profile with metadata
  - CSV preview in `/out/review_sheet_preview.csv`
- **Compliance**: Read-only access, no modification of source workbook

### Module 11 (M11) - Streamlit UI for Excel Review
- **Purpose**: Professional web interface for Excel Review with KPI overview and chat functionality
- **Key Components**:
  - `src/ui/excel_review_app.py`: Main Streamlit application
  - Integration with existing Excel reader and LM Studio chat
- **Features**:
  - KPI dashboard (row counts, comments, AI suggestions)
  - Interactive chat interface with dataset context
  - Read-only mode with compliance guardrails
  - Clean, minimal UI
- **How to Run**:
  ```bash
  streamlit run src/ui/excel_review_app.py
  ```
- **Compliance**: Read-only access only, all AI outputs are suggestions, no writes to validated Excel file

## Extension Ideas
- CI workflow for tests and linting
- Smaller optional dependency groups for reader-only, UI, and RAG modes
- Packaged CLI entry points instead of direct script execution

## Compliance Notes
- All modules operate in assistive mode only
- No overwriting of validated Excel cells or macros
- AI outputs written only to new columns prefixed with "AI_" or to new files in `/out/`
