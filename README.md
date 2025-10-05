# infoXtract — Automated Information Extraction with Google's **LangExtract**

A lightweight, reproducible pipeline for **structured information extraction** from PDFs using
[LangExtract](https://github.com/google/langextract)* and LangChain loaders. The system is optimized for
biomedical/scientific papers but is generic enough for any long-form text.

> **What this does**  
> Given a folder of PDFs and a `descriptions.json` (your extraction schema), the pipeline will:
> 1) read and OCR the PDFs, 2) extract exact spans that match your schema using LangExtract with
> few-shot examples, and 3) write both machine‑readable JSONL and an **interactive HTML visualization**
> that highlights all extracted spans in context.

\* If you are targeting a non‑Google model/provider, LangExtract can be configured accordingly (see **Configuration**).


---

## 🔧 Features
- **Schema‑driven extraction** (via `descriptions.json`): “return the exact value; do not paraphrase.”
- **Few‑shot guidance** with `infoXtract/get_examples.py` to enforce exact span extraction + attributes.
- **Robust PDF ingestion** with `PyMuPDFLoader` and optional OCR via Tesseract.
- **Fast & scalable** processing with batched extraction, worker pools, and bounded char buffers.
- **Rich outputs**:
  - `{paper}_extractions.jsonl` — fenced, machine-readable extractions.
  - `{paper}_visualization.html` — interactive span-highlighting report.
- **Drop‑in**: just put PDFs into `papers/`, define your schema, run `python main.py`.

> **Security note**: The original repository mentions **“Security check has been disabled”** in the packed file.  
> Treat this project like you would the original repo—avoid committing secrets and handle data with care.


---

## 🗂️ Repository Layout
```
infoXtract/
  extract_values.py      # Extraction core: builds prompt, runs LangExtract, saves JSONL + HTML
  get_examples.py        # Few-shot examples that shape extraction behavior
  read_file.py           # PDF reader (PyMuPDF + Tesseract OCR for images)
.gitignore
config.py                # Runtime configuration (model, batching, dirs, etc.)
main.py                  # CLI entrypoint: batch over all PDFs in `papers/`
```

---

## 🚀 Quickstart

### 1) Environment
```bash
# Python 3.10+ recommended
python -m venv .venv
source .venv/bin/activate            # (Windows) .venv\Scripts\activate
pip install -U pip

# Core deps (pin versions as needed)
pip install langchain-community python-dotenv tqdm
pip install "pymupdf<1.25"           # PyMuPDF
pip install pytesseract              # Only if you want OCR for embedded images
# LangExtract (install per your environment)
# e.g., pip install langextract   (replace with the actual package when available)
```

> **Tesseract**: If OCR is required, install the system binary:  
> macOS: `brew install tesseract` • Ubuntu: `sudo apt-get install tesseract-ocr` • Windows: Install from tesseract-ocr project page.

### 2) Credentials & Model
This template defaults to a generic LangExtract usage. In `config.py`:
- `api_key`: pulled from `.env` as `OPENAI_API_KEY` by default.  
  If you use Gemini/Google or another provider, set the right env var and map it here.
- `model_id`: default `"gpt-4.1-mini"` with a note for `"gemini-2.5-flash"` — pick what you have access to.

Example `.env`:
```env
# If using OpenAI-compatible endpoint
OPENAI_API_KEY=sk-...

# If using Google/Gemini with LangExtract, either:
#   - switch to a GOOGLE_API_KEY variable and
#   - update config.py to read it, and
#   - set model_id to a Gemini model (e.g., gemini-2.0-pro, gemini-2.5-flash)
GOOGLE_API_KEY=...
```

If you’re targeting **Google Gemini** via LangExtract:
1. Change `Config.api_key` to read `GOOGLE_API_KEY`.
2. Change `Config.model_id` to a Gemini model, e.g. `"gemini-2.5-flash"`.
3. Ensure your LangExtract install/routes support Gemini for extraction.

### 3) Project Folders
Create expected directories (gitignored by default):
```bash
mkdir -p papers data output output/visualization
```

### 4) Define Your Extraction Schema
Create `data/descriptions.json` describing what to extract (high-level keys + optional value lists).
**Example**:
```json
{
  "Journal": [],
  "Publication Year": [],
  "Country of First Author": [],
  "Study design": ["prospective", "retrospective", "cross-sectional", "observational", "RCT"],
  "Patient population": [],
  "Coagulation Testing": ["Prothrombin time", "Activated partial thromboplastin time", "Thrombin time"]
}
```
- Each **key** becomes a requested field.
- If the list is **non-empty**, those entries are shown to the extractor for **exact matching**.
- If a value is **not found**, the system returns `"No value found"` (on purpose—no paraphrase).

### 5) (Optional) Shape Behavior with Few‑Shot Examples
Edit `infoXtract/get_examples.py`. The provided example shows how to anchor exact spans and attach
**attributes** to an extraction class (e.g., a “Study design” with structured subfields).

### 6) Add PDFs
Drop your files into `papers/` (e.g., `papers/Smith_2024_DOAC.pdf`).

### 7) Run
```bash
python main.py
```
You’ll see progress logs and timings per file. Outputs land in:
```
output/
  <paper>_extractions.jsonl
  visualization/<paper>_visualization.html
```

Open the HTML to review **highlighted spans in context**.


---

## ⚙️ Configuration (in `config.py`)
| Field               | Meaning                                                                 | Default              |
|---------------------|-------------------------------------------------------------------------|----------------------|
| `api_key`           | Provider API key (env-loaded).                                          | `OPENAI_API_KEY`     |
| `model_id`          | Target model for LangExtract.                                           | `gpt-4.1-mini`       |
| `temperature`       | Kept at `0.0` for deterministic, exact-span extraction.                 | `0.0`                |
| `batch_length`      | Characters per extraction batch.                                        | `20`                 |
| `max_workers`       | Parallel workers for extraction.                                        | `20`                 |
| `max_char_buffer`   | Max buffered chars before a flush.                                      | `1000`               |
| `data_dir`          | Where `descriptions.json` lives.                                        | `data`               |
| `paper_dir`         | Input PDFs folder.                                                      | `papers`             |
| `output_dir`        | Output JSONL folder.                                                    | `output`             |
| `visualization_dir` | Output HTML visualization folder.                                       | `output/visualization` |
| `extraction_passes` | How many LangExtract passes to run (multi-pass can improve recall).     | `1`                  |

> Tuning `batch_length`, `max_workers`, and `max_char_buffer` helps balance throughput vs. rate limits.


---

## 📤 Outputs
### 1) JSONL Extractions
Produced by `lx.io.save_annotated_documents`. Each line is a fenced record with extracted classes,
their exact spans, and any attributes. Ideal for downstream analytics and audits.

### 2) Interactive HTML
Generated by `lx.visualize(...)`, saved to `output/visualization/*.html` for easy manual review.


---

## 🧪 Programmatic Usage
If you’d rather call extraction directly:
```python
from infoXtract.extract_values import extract_values

# expects `My_Paper.pdf` to exist at papers/My_Paper.pdf
extract_values("My_Paper")
```

---

## 🔐 Security & Privacy
- The packed file noted: **“Security check has been disabled.”** Treat sensitive PDFs accordingly.
- Do **not** commit API keys; keep them in `.env` (already gitignored).
- If handling PHI/PII, ensure your model/provider and deployment meet organizational policies.


---

## 🩺 Domain Tips (Biomedical Example)
- Keep descriptions **precise** (“return exact value”) so the model copies spans rather than paraphrasing.
- Use attributes in examples to capture structured subfields (e.g., “Peak level (2–4 h)”, “Reagent type”).
- Avoid extracting from **References** by rule (already enforced in prompt).


---

## 🛠️ Troubleshooting
- **No OCR text**: Install Tesseract and keep `TesseractBlobParser()` in `read_file.py`.
- **Empty extractions**: Confirm your `descriptions.json` keys actually occur in the PDF text.
- **Provider errors/rate limits**: Reduce `max_workers`, increase `batch_length`, or enable retries.
- **Using Gemini/Google**: Set `GOOGLE_API_KEY`, update `config.py`, verify your LangExtract build supports Gemini.

---

## 🙌 Acknowledgments
- **LangExtract** for high‑fidelity structured extraction.
- **LangChain** community loaders for robust PDF ingestion.
- **PyMuPDF** and **Tesseract** for hybrid text + image OCR support.
