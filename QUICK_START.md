# 🚀 Quick Start Guide

## For First-Time Users Who Clone This Repo

### **Prerequisites:**
1. Python 3.11+ installed
2. LM Studio downloaded and running (optional; not needed for offline demo)

---

## ⚡ **Quick Test (Without LM Studio)**

### **1. Clone the repo:**
```bash
git clone https://github.com/NavidBroumandfar/Agentic-Excel-Review-Template.git
cd Agentic-Excel-Review-Template
```

### **2. Install core dependencies:**
```bash
pip install -r requirements-core.txt
```

### **3. Ensure the dummy workbook exists:**
```bash
python scripts/create_sample_workbook.py
```

### **4. Test Excel reader:**
```bash
python -c "from src.excel.excel_reader import read_review_sheet; from src.utils.config_loader import load_config; df, profile = read_review_sheet(load_config()); print(f'✅ Loaded {profile.row_count} rows from {profile.sheet_name}')"
```

**Expected output:**
```
✅ Loaded 5 rows from ReviewSheet
```

### **5. View sample data:**
```bash
python -c "import pandas as pd; df = pd.read_excel('data/Sample_Review_Workbook.xlsx'); print(df)"
```

### **6. Run the offline demo pipeline:**
```bash
python src/run_excel_review_demo.py --n 5 --offline-demo
```

This creates deterministic synthetic `AI_*` suggestions in `out/excel_review_demo.csv` without LM Studio, RAG, network calls, or private data.

### **7. Run the offline Streamlit demo:**
```bash
pip install -r requirements-ui.txt
streamlit run src/ui/excel_review_app.py
```

Open the Overview tab and click **Run offline demo**. You should see generated `AI_*` columns in the analysis results table without starting LM Studio.

---

## 🤖 **Full Demo (With LM Studio)**

For the full RAG + UI demo path, install the aggregate requirements:

```bash
pip install -r requirements.txt
```

### **1. Start LM Studio:**
- Download from https://lmstudio.ai
- Load a model (e.g., Llama 3, Mistral)
- Go to "Local Server" tab
- Click "Start Server"
- Verify running at: `http://127.0.0.1:1234/v1`

### **2. Test LM Studio connection:**
```bash
cd src/utils
python lmstudio_smoketest.py
cd ../..
```

**Expected:** `LM Studio connection OK`

### **3. Run demo pipeline:**
```bash
python src/run_excel_review_demo.py --n 5
```

This will:
- Load 5 sample rows
- Call LM Studio for AI suggestions
- Generate `out/excel_review_demo.csv` with AI columns
- Create JSONL logs in `logs/`

---

## 📊 **What the Demo Does**

1. **Reads** sample Excel file (5 dummy rows)
2. **Retrieves** context from SOP documents (if available)
3. **Calls** local LLM via LM Studio
4. **Generates** AI suggestions with confidence scores
5. **Writes** to CSV with AI_ columns
6. **Logs** everything to JSONL for audit

Use `--offline-demo` when you want deterministic demo output without LM Studio or RAG.

---

## 🎨 **Run the Python Demo Script**

```bash
python Agentic_Excel_Review_Demo.py
```

This generates diagrams and visualizations showing the architecture.

---

## 🌐 **Run the Streamlit UI (NEW!)**

The project now includes a professional web interface for interactive exploration and AI-powered chat!

### **Launch the UI:**

**Windows:**
```batch
run_ui.bat
```

**Mac/Linux:**
```bash
chmod +x run_ui.sh  # First time only
./run_ui.sh
```

**Or directly:**
```bash
streamlit run src/ui/excel_review_app.py
```

### **UI Features:**

1. **📊 Overview Tab:**
   - Real-time KPIs (total rows, comments, reviewers)
   - Interactive data preview
   - One-click offline demo analysis (5-50 rows) without LM Studio
   - Optional LM Studio analysis for local model inference
   - Top AI suggestions visualization
   - Export to CSV

2. **💬 Chat Tab:**
   - Ask questions about your data in natural language
   - Context-aware AI assistant (knows your dataset)
   - Suggested questions for quick start
   - Full conversation history
   - Powered by local LLM (LM Studio)

3. **📖 Presentation Tab:**
   - Bilingual interface (French/English)
   - System architecture overview
   - Project roadmap
   - Design principles
   - Technical stack details

4. **Pitch Tab:**
   - Public-facing visual summary
   - Before/after workload estimates
   - Implementation roadmap and value framing

### **Requirements for UI:**
- Core + UI dependencies installed:
  ```bash
  pip install -r requirements-core.txt -r requirements-ui.txt
  ```
- LM Studio running only for chat and LM Studio analysis mode
- Properly configured `config.json`

The UI will open automatically in your browser at `http://localhost:8501`

---

## 📝 **Sample Data Structure**

The included `data/Sample_Review_Workbook.xlsx` contains:

| RecordID | ReviewComment | Status |
|----------|---------------|--------|
| 1 | User reported delay in delivery... | Open |
| 2 | Incorrect item delivered... | Open |
| 3 | Billing discrepancy resolved... | Closed |

**All dummy data - no real information.**

---

## 🔧 **Configuration**

Edit `config.json` to customize:
```json
{
  "input_file": "data/Sample_Review_Workbook.xlsx",
  "sheet_name": "ReviewSheet",
  "out_dir": "out",
  "lm_studio_url": "http://127.0.0.1:1234/v1"
}
```

---

## 🆘 **Troubleshooting**

### **Issue:** "No module named 'src'"
**Solution:** Run from repo root, not from subdirectory

### **Issue:** "Cannot connect to LM Studio"
**Solution:** 
1. Check LM Studio is running
2. Server started on port 1234
3. Try: `curl http://127.0.0.1:1234/v1/models`

### **Issue:** "File not found: Sample_Review_Workbook.xlsx"
**Solution:** Run from repo root:
```bash
python scripts/create_sample_workbook.py
```

---

## ✅ **Success Indicators**

For the quick test without LM Studio, you should see:
```
✅ Loaded 5 rows from ReviewSheet
```

For the offline demo, you should see:
```
Mode: offline_demo
[SUCCESS] Demo completed successfully!
```

For the full demo with LM Studio, the smoke test should end with:
```
LM Studio connection OK
```

---

## 📚 **Next Steps**

1. Read `README.md` for full documentation
2. Check `docs/Project_Structure.md` for architecture
3. Explore `src/` modules
4. Run `python src/run_excel_review_demo.py --n 5 --offline-demo`
5. Replace sample data with your own Excel file when you are ready
6. Place your SOP documents in `data/docs/` only if you want to test optional RAG

---

**Enjoy building agentic AI workflows!** 🚀

