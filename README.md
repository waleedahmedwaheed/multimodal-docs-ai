# Multimodal Docs AI

Multimodal document AI starter for PDFs, screenshots, and mixed image-text extraction.

Vision models plus structured extraction are now a default building block for invoices, IDs, reports, and knowledge bases.

## Features

- File intake for PDFs and images
- Page-level notes and table stubs
- JSON extraction output
- Ready to plug into RAG pipelines

## Project layout

```text
src/
  extract.py     # extraction entrypoint
  schemas.py     # output schema helpers
samples/         # drop sample docs here
requirements.txt
```

## Quick start

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
python -m src.extract --file samples/invoice.png
```

## Pipeline

```text
Document -> pages/images -> vision model -> structured JSON -> downstream app
```

## Roadmap

- [ ] Invoice / receipt schemas
- [ ] Table reconstruction
- [ ] Batch folder processing
- [ ] Confidence scores per field

## License

MIT
