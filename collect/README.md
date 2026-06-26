Quant research pipeline

This small pipeline queries OpenAlex and arXiv for quant-trading related papers, resolves OA PDFs via Unpaywall, and stores metadata in a SQLite database.

How to run
1. Create a virtualenv and install requirements:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

2. Run the collector (example):

```bash
python -m collect.run --query "quantitative trading" --max 20
```

Notes
- This pipeline respects APIs and will only download OA PDFs.
- For large crawls, slow down requests and obey API terms.
