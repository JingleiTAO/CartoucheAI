# CartoucheAI

Intelligent document processing pipeline that turns unorganized engineering drawings (PDFs/scans) into a searchable, structured digital catalog. Combines computer vision (OpenCV), OCR (PaddleOCR), and semantic scoring to extract metadata from title blocks (cartouches).

---

## The Problem

In large infrastructure programmes (e.g. SNCF, Grand Paris Express), legacy data is often fragmented. Drawings from 10–20 years ago are stored as non-searchable scans or hand-drawn sketches. Manual indexing is costly and error-prone. CartoucheAI automates extraction and cataloguing of title-block metadata.

## Key Features

- **Dual-track detection**: Detects whether a PDF is native vector or raster scan and chooses the right processing path.
- **Geometry-based ROI**: Uses physical dimensions (mm) instead of fixed pixel ratios to locate title blocks across A0–A4.
- **Image preprocessing**: Deskewing (e.g. Hough), adaptive binarization, and denoising for poor-quality scans.
- **Multi-candidate scoring**: Weighted scoring (regex, geometry, context) to separate drawing numbers from scales, dates, etc.
- **Human-in-the-loop**: Confidence thresholds to flag low-certainty results for manual review.

## Tech Stack

| Layer       | Technology |
|-------------|------------|
| Backend     | Python, FastAPI |
| OCR         | PaddleOCR (PP-Structure) |
| PDF         | PyMuPDF (fitz) |
| Vision      | OpenCV |
| Frontend    | Streamlit |
| LLM fallback| OpenAI API (e.g. GPT-4o-mini) |

---

## Project Structure

```
CartoucheAI/
├── backend/
│   ├── app/
│   │   ├── main.py              # FastAPI entry, routes to core interfaces
│   │   ├── api/                 # API routes (versioned)
│   │   │   └── v1/
│   │   │       └── endpoints/
│   │   │           └── process.py  # Streamlit endpoint
│   │   ├── core/                # Core logic
│   │   │   ├── pdf_detector.py  # Vector vs scan detection
│   │   │   ├── image_preprocessor.py  # Deskew, binarize, denoise
│   │   │   ├── roi_manager.py   # Physical units & corner polling
│   │   │   ├── ocr_engine.py   # PaddleOCR wrapper
│   │   │   ├── llm_client.py   # External LLM API client
│   │   │   ├── semantic_parser.py  # Multi-candidate scoring
│   │   │   └── cataloger.py    # Normalization & export
│   │   ├── models/             # Pydantic schemas & DB models
│   │   └── utils/              # Helpers (units, colours, etc.)
│   ├── tests/
│   └── .env                    # Secrets (not committed)
├── frontend/                   # Streamlit app
├── data/
│   ├── raw/                    # Input PDFs
│   └── processed/              # Cropped title-block images
├── scripts/                    # Batch conversion (e.g. DWG → PDF)
├── notebooks/                  # Experiments & notes
├── interfaces.py               # I/O contracts for core modules
├── environment.yml             # Conda env
├── requirements.txt            # pip fallback
├── .gitignore
└── README.md
```

---

## Input & Output

**Input**

- Format: PDF (native or scanned).
- Scope: Single or multi-page (processed page by page).

**Output**

- Structured metadata: drawing number, project name, revision, date, designer, etc.
- Confidence score: 0.0–1.0.
- Export formats: JSON, Excel (.xlsx), CSV.

---

## Quick Start

### Prerequisites

- Python 3.9+
- (Windows) C++ Redistributable for PaddleOCR

### Installation

1. Clone the repo:

   ```bash
   git clone https://github.com/JingleiTAO/CartoucheAI.git
   cd CartoucheAI
   ```

2. Create and activate the project environment (Conda preferred):

   ```bash
   conda env create -f environment.yml
   conda activate cartouche
   ```

   Or with venv: `python -m venv venv` then `source venv/bin/activate`, and:

   ```bash
   pip install -r requirements.txt
   ```

3. Configure secrets: create `backend/.env` (not committed). Example:

   ```env
   OPENAI_API_KEY=
   ```

### Usage

<!-- TODO: How to run FastAPI server and Streamlit frontend -->

---

## Dataset & Benchmarking

<!-- TODO: Dataset used for training/testing (e.g. SNCF Open Data, Sydney DA Tracker, etc.) -->

---

## Release

- v0.0.1 MVP release

---

## License

<!-- TODO: e.g. MIT – add a LICENSE file -->

---

*CartoucheAI* — from legacy drawings to structured catalog.
