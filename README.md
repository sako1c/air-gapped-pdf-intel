# Air-Gapped PDF Intelligence Extractor

A sovereign, 100% offline intelligence analysis pipeline designed to ingest unstructured PDF reports and extract structured threat assessments and key entities without any external cloud dependency.

## Architecture
`Local PDF Document` ➔ `Python Extraction (pypdf)` ➔ `Local LLM Server (Qwen2.5-14B via LM Studio)` ➔ `Structured Intelligence Briefing`

## Features
- **Zero Data Leakage:** Runs completely air-gapped on local GPU hardware.
- **Automated Entity & Threat Extraction:** Summarizes multi-page reports and identifies key actors, vessels, organizations, and geopolitical risks.

## Quickstart
1. Start a local OpenAI-compatible LLM server (e.g., LM Studio on `http://localhost:1235/v1`).
2. Install dependencies:
   ```bash
   pip install openai pypdf
   ```
3. Place your target document as `rapport.pdf` in the root folder and run:
   ```bash
   py analyse_pdf.py
   ```
