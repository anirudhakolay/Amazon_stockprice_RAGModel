# Project: NIFTY Data Tools

Small collection of scripts and CSV datasets for working with NIFTY-50 stock data and related experiments.

## Overview

This repository contains tools for processing, merging and experimenting with stock CSV data (NIFTY-50 and company-level CSVs), plus a few project folders for experiments and RAG (retrieval-augmented generation) work.

## Quick Start

- Install Python 3.8+ and create a virtual environment if desired:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt  # optional if you have a requirements file
```

- Run the main script (data processing / analysis entrypoint):

```bash
python main.py
```

## Key Files & Folders

- `main.py`: Primary script used for data processing or orchestration.
- `vectDb.py`: Utilities for vector DB or embedding-related workflows used in experiments.
- `data.csv`, `merged_output.csv`: Example input/output CSV files for processing pipelines.
- `archive/`: Many per-company CSVs (historical data) and `stock_metadata.csv`.
- `expedia_project/`, `RAG2/`: Experimental project folders containing additional scripts and data.

## Notes

- The repo appears to be data-centric; check `main.py` and `vectDb.py` to understand the expected CSV formats and any external dependencies (pandas, numpy, or ML libraries).
- If you plan to use RAG or a vector DB, inspect the `chroma_db_amazon_rag_bot/` folder under `RAG2/` for SQLite or Chroma artifacts.

## Suggested Next Steps

- Add a `requirements.txt` enumerating runtime dependencies.
- Add usage examples or a short walkthrough in `main.py`'s docstring or this README.

## License

Add a license file if you intend to open-source this project. MIT is a simple permissive choice.

---
If you'd like, I can (1) infer dependencies and create a `requirements.txt`, (2) add usage examples for `main.py`, or (3) update the README with more detailed instructions — tell me which.
