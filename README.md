# Agentic Excel Review Template

[![Agentic Excel Review Template. How can a reviewer check a suggestion without overwriting the source?](docs/visuals/cover.svg)](https://github.com/NavidBroumandfar/Agentic-Excel-Review-Template/wiki)

![CI](https://github.com/NavidBroumandfar/Agentic-Excel-Review-Template/actions/workflows/ci.yml/badge.svg)

A local-first template for adding AI-assisted review to Excel workflows. It reads synthetic or user-provided workbooks safely, produces `AI_*` suggestions in new outputs, supports deterministic offline demos, and can optionally use local LM Studio inference and local RAG over SOP-like documents.

<picture>
  <source media="(max-width: 760px)" srcset="docs/visuals/workflow-mobile.svg">
  <img width="100%" src="docs/visuals/workflow.svg" alt="The read step preserves the input. The offline demo produces a CSV, while workbook writes use a separate backup path.">
</picture>

[Workbook reader](src/excel/excel_reader.py) · [Review logic](src/ai/orchestrator.py) · [Writer](src/excel/excel_writer.py)

## Author

**Navid Broumandfar**  
*AI Systems & Cognitive Automation Architect | Applied AI Engineer | Data Science MSc*

This repository is a reusable public template, not a SaaS product and not a production validation package. It is intended to show the shape of a safer Excel AI review workflow: read-only ingestion, optional local model calls, optional local retrieval, explicit output columns, backups for writer paths, and JSONL audit logs.

---

## What You Can Verify In 60 Seconds

```bash
pip install -r requirements-core.txt
python scripts/create_sample_workbook.py
python src/run_excel_review_demo.py --n 5 --offline-demo
```

That path runs without LM Studio, RAG packages, cloud APIs, or private data. It reads the synthetic sample workbook and writes deterministic demo suggestions to `out/excel_review_demo.csv`.

For the visual path:

```bash
pip install -r requirements-core.txt -r requirements-ui.txt
streamlit run src/ui/excel_review_app.py
```

Open the Overview tab and click **Run offline demo** to see `AI_*` suggestions in the UI without LM Studio.

## What This Project Is

This is a **modular agentic AI review template** designed for Excel-based review processes. It demonstrates:

- **Safe, read-only Excel ingestion** with automatic header detection
- **Deterministic offline demo mode** for clone-and-run demos and CI
- **Optional RAG (Retrieval-Augmented Generation)** over SOP-like documents
- **Optional local LLM integration** via LM Studio
- **Agentic orchestration** with step-by-step logging
- **Audit-oriented output discipline**: AI outputs go to new `AI_*` columns/files, never overwriting validated cells in reader paths

### Use Cases

This template is ideal for:
- Monthly review processes (quality, compliance, audit)
- Excel workbooks with comment fields requiring interpretation
- Teams needing AI assistance without cloud data sharing
- Organizations with validated Excel workflows that need AI augmentation

---

## 🚀 Key Features

### ✅ Excel Reader (Module 1)
- Read-only access to Excel workbooks
- Automatic header detection and data profiling
- CSV preview export for downstream processing
- Zero modification of source files

### 🤖 AI Review Assistant (Module 2)
- Deterministic offline demo suggestions for CI and public demos
- Optional RAG-based context retrieval from local document corpus
- Optional LM Studio integration for local inference
- Structured output: suggested actions, confidence scores, rationale
- JSONL logging for full audit trail

### 📝 Safe Writer (Module 3)
- Writes AI suggestions to new columns prefixed with `AI_`
- Never overwrites validated cells
- Backup creation before any write operation

### 📊 Logging & Traceability (Module 4)
- Centralized JSONL log management
- Monthly metrics aggregation
- Tableau-ready CSV exports

### 🧠 Advanced Modules
- **Taxonomy Manager (M5)**: Standardized classification with fuzzy matching
- **SOP Indexer (M6)**: ChromaDB/FAISS vector search over documents
- **Model Card Generator (M7)**: Compliance documentation automation
- **Correction Tracker (M8)**: AI vs. human decision comparison
- **Publication Agent (M9)**: Automated report generation (HTML/email)
- **Orchestrator (M10)**: End-to-end pipeline execution

### 💬 Streamlit UI (Module 11)
- Interactive web interface for reviewing results
- One-click offline demo analysis without LM Studio
- Chat with your Excel data using local LLM when LM Studio is running
- KPI dashboard and visualization
- Zero-write mode for safety

### UI Preview

The UI supports a no-model path: launch Streamlit, click **Run offline demo**, and inspect generated `AI_*` columns.

![Streamlit overview desktop](docs/assets/ui-overview.png)

![Streamlit overview mobile](docs/assets/ui-overview-mobile.png)

---

## 📁 Architecture

```
src/
 ├── ai/
 │   ├── review_assistant.py       # RAG + LLM inference
 │   ├── correction_tracker.py     # AI vs human comparison
 │   ├── publication_agent.py      # Report generation
 │   └── orchestrator.py           # Pipeline orchestration
 ├── excel/
 │   ├── excel_reader.py           # Safe read-only Excel access
 │   └── excel_writer.py           # AI_ column writer
 ├── utils/
 │   ├── sop_indexer.py            # RAG document indexing
 │   ├── taxonomy_manager.py       # Classification management
 │   ├── config_loader.py          # Configuration
 │   └── lmstudio_smoketest.py     # LM Studio connectivity test
 ├── logging/
 │   └── log_manager.py            # Centralized JSONL logging
 ├── compliance/
 │   └── model_card_generator.py   # Model documentation
 └── ui/
     └── excel_review_app.py       # Streamlit UI
```

---

## 🛠️ Quick Start

### Prerequisites

1. **Python 3.11+**
2. **LM Studio** (optional; required only for local LLM inference)
   - Download from [lmstudio.ai](https://lmstudio.ai)
   - Load a model (e.g., Llama 3 or Mistral)
   - Start the local server (default: `http://127.0.0.1:1234/v1`)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/NavidBroumandfar/Agentic-Excel-Review-Template.git
   cd Agentic-Excel-Review-Template
   ```

2. **Install dependencies**
   ```bash
   # Core Excel reader/writer and tests
   pip install -r requirements-core.txt

   # Optional: add Streamlit UI dependencies
   pip install -r requirements-ui.txt

   # Optional: full demo install, including RAG/vector dependencies
   pip install -r requirements.txt
   ```

   Dependency groups:
   - `requirements-core.txt`: Excel reader/writer, config, local LM Studio client, logging, reporting helpers.
   - `requirements-ui.txt`: Streamlit and visual demo dependencies. Install with core unless using `requirements.txt`.
   - `requirements-rag.txt`: Optional ChromaDB/FAISS/SentenceTransformers/PDF/DOCX stack for SOP retrieval.
   - `requirements-dev.txt`: Minimal dependencies for CI and `unittest` verification.

3. **Prepare your data**
   - Place your Excel workbook in `./data/` (e.g., `Sample_Review_Workbook.xlsx`)
   - Place any SOP documents in `./data/docs/` for RAG indexing
   - Update `config.json` with your file paths
   - If the sample workbook is missing, regenerate it with:
     ```bash
     python scripts/create_sample_workbook.py
     ```

4. **Start LM Studio** (for AI analysis/chat)
   - Open LM Studio
   - Load a model
   - Go to 'Local Server' tab and click 'Start Server'
   - Verify it's running at `http://127.0.0.1:1234/v1`

### Run the Demo

**Option A: Offline CLI Demo (no LM Studio or RAG required)**
```bash
python src/run_excel_review_demo.py --n 5 --offline-demo
```

This uses only synthetic sample data and deterministic rule-based `AI_*` suggestions. It is the recommended first check after cloning.

**Option B: Offline Streamlit Demo**
```bash
pip install -r requirements-core.txt -r requirements-ui.txt
streamlit run src/ui/excel_review_app.py
```

Then click **Run offline demo** in the Overview tab. This uses the same deterministic synthetic suggestion path as the CLI.

**Option C: Python Script**
```bash
python Agentic_Excel_Review_Demo.py
```

**Option D: Jupyter Notebook**
```bash
jupyter notebook Agentic_Excel_Review_Demo.ipynb
```

**Option E: Streamlit UI With LM Studio**
```bash
# Windows
run_ui.bat

# Mac/Linux
bash run_ui.sh
```

**Option F: Command Line With LM Studio**
```bash
python src/run_excel_review_demo.py --n 10
```

This will:
- Test LM Studio connection unless `--offline-demo` is used
- Load sample rows from your Excel file
- Retrieve relevant context from SOP documents when optional RAG is installed and configured
- Call the local LLM for analysis, or generate deterministic offline suggestions
- Generate AI suggestions with confidence scores
- Export results to `./out/excel_review_demo.csv`
- Log all inferences to `./logs/`

---

## ⚙️ Configuration

Edit `config.json`:

```json
{
  "input_file": "data/Sample_Review_Workbook.xlsx",
  "sheet_name": "ReviewSheet",
  "out_dir": "out",
  "preview_rows": 200,
  "lm_studio_url": "http://127.0.0.1:1234/v1"
}
```

You can also use environment variables:
- `EXCEL_REVIEW_INPUT_FILE`
- `EXCEL_REVIEW_SHEET_NAME`
- `EXCEL_REVIEW_OUT_DIR`
- `EXCEL_REVIEW_PREVIEW_ROWS`

---

## 📊 Example Output

After running the demo, you'll get:

- **CSV with AI suggestions**: `out/excel_review_demo.csv`
  - Original columns + `AI_SuggestedAction`, `AI_Confidence`, `AI_Rationale`
- **JSONL audit logs**: `logs/excel_review_assistant.jsonl`
  - Trace of each inference attempt with input/output/timestamps
- **Visualizations**: Charts of suggestion distribution and confidence

---

## 🔒 Compliance & Safety

This template is designed with validated workflows in mind:

1. **Read-Only by Default**: Excel reader never modifies source files
2. **AI_ Column Convention**: All AI outputs use the `AI_` prefix
3. **Backup Creation**: Writer module creates backups before any modification
4. **Full Audit Trail**: JSONL logs capture every inference
5. **Local-First Inference**: Offline demo and LM Studio paths do not call cloud APIs
6. **Assistive Mode**: Human review required for all AI suggestions

### Compliance Header

All modules include a compliance notice:

```python
# ⚠️ Compliance Notice:
# This is a template for assistive AI on top of a validated Excel process.
# It must NOT overwrite original validated cells/ranges.
# All AI outputs must be written to new columns prefixed with "AI_".
```

---

## 🧪 Testing

Run the test suite:

```bash
python scripts/create_sample_workbook.py
python src/run_excel_review_demo.py --n 5 --offline-demo
python -m unittest discover -s tests
python -m compileall -q src app scripts Agentic_Excel_Review_Demo.py
python scripts/sanitize_scan.py
```

---

## 📚 Documentation

- `docs/LM_STUDIO_SETUP.md` - Detailed LM Studio setup guide
- `docs/Project_Structure.md` - Architecture overview
- `src/ui/README.md` - Streamlit interface guide
- `QUICK_START.md` - First-run commands and troubleshooting
- `CHANGELOG.md` - Public project change history

---

## 🗺️ Roadmap

Modules marked with ✅ are complete:

- ✅ **M1**: Excel Reader
- ✅ **M2**: AI Review Assistant (RAG + LLM)
- ✅ **M3**: Excel Writer (Safe AI_ Columns)
- ✅ **M4**: Log Manager & QA Traceability
- ✅ **M5**: Taxonomy Manager
- ✅ **M6**: SOP Indexer (RAG)
- ✅ **M7**: Model Card Generator
- ✅ **M8**: Correction Tracker Agent
- ✅ **M9**: Publication Agent
- ✅ **M10**: LLM Integration + Demo Orchestrator
- ✅ **M11**: Streamlit UI

**Future Enhancements:**
- **M12**: QA Dashboards with Tableau integration
- **M13**: Optional governed data connectors for historical analysis
- **M14**: Multi-model comparison and A/B testing

---

## Product Direction

Keep this repository as a serious reusable template for now.

Do not turn it into a SaaS product or package yet. The next quality bar is stronger clone-and-run confidence: offline demo behavior, clearer dependency lanes, CI coverage, documented writer safety, and a UI path that remains useful when LM Studio is not running. A package or hosted product would need a narrower API contract, stronger test fixtures, versioning, security review, and real user validation.

---

## 🙋 Who Is This For?

This template is designed for:

- **Data Scientists** building agentic AI pipelines
- **AI Engineers** integrating local LLMs into existing workflows
- **Analytics Teams** working with Excel-based processes
- **Compliance Teams** needing audit trails and read-only AI assistance
- **Organizations** exploring AI without cloud dependencies

---

## 🛡️ License

This project is open-source and available under the MIT License. Feel free to use, modify, and distribute as needed.

---

## 🤝 Contributing

Contributions welcome! Please:

1. Fork the repository
2. Create a feature branch
3. Submit a pull request with clear description

---

## 📧 Contact

For questions, suggestions, or collaboration opportunities, please open an issue on GitHub.

---

## 🙏 Acknowledgments

Built with:
- **LM Studio** for local LLM inference
- **ChromaDB** for vector storage
- **Streamlit** for the web interface
- **pandas**, **openpyxl** for Excel handling

---

**Note**: This is a template repository. Replace sample data with your own Excel workbooks and documents. Ensure you comply with your organization's data governance policies before deploying in production.
