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

## RAG2: Running the Retrieval-Augmented Generation (RAG) demo

This project includes a `RAG2/` demo folder that uses Ollama + LangChain-style prompts to answer questions about dataset content.

Prerequisites
- macOS or Linux (instructions below are macOS-focused).
- Python 3.8+ installed.
- Ollama (local LLM runtime) installed and running.

Install Ollama (macOS - suggested)

1. Visit https://ollama.com and follow the official installer for macOS, or use Homebrew if available:

```bash
# If you use Homebrew and Ollama provides a tap:
# brew install ollama
```

2. Start Ollama (if required by your install). The Ollama desktop app may start automatically; otherwise follow the Ollama docs to run the daemon or service.

Pull or install a model

- The `RAG2/main.py` expects a model named `llama3.2` in the Ollama runtime. Either pull that model or change the `model` name in `RAG2/main.py` to a model you have available.

Example (if using Ollama CLI):

```bash
# Example only — check Ollama docs for the exact pull command for your model
# ollama pull llama3.2
```

Python environment and dependencies

1. Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

2. Install common dependencies used by the project. This repository does not include a finalized `requirements.txt`; here's a suggested minimal set you can install manually:

```bash
pip install pandas langchain-ollama langchain-core chromadb
```

Note: package names may vary; run `pip install` on the libraries your code imports if an import error occurs.

Running the demo

1. Ensure Ollama is running and a compatible model is available.
2. From the project root run the RAG2 demo directly:

```bash
python RAG2/main.py
```

What `RAG2/main.py` does
- Uses `OllamaLLM` from `langchain_ollama` and `ChatPromptTemplate` from `langchain_core` to build a simple prompt chain.
- The script references `vectDb.retriever` — `RAG2/vectDb.py` should implement a `retriever` function or object that returns relevant context for a query.

Inspect `RAG2/vectDb.py` before running
- Open `RAG2/vectDb.py` and verify the retriever implementation and any external DB (Chroma / SQLite) paths. The demo currently passes an empty data list into the prompt chain; to enable RAG replace the empty data with `retriever.invoke(question)` or similar per `vectDb.py`'s API.

Troubleshooting
- ImportError: install the missing Python package and re-run.
- Model not found: either pull the model into Ollama or change `model` in `RAG2/main.py` to a local model name.
- If using a vector DB (Chroma/SQLite), ensure the DB file exists and paths in `vectDb.py` are correct.

