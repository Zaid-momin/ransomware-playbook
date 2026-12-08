# Ransomware Incident Response Playbook Generator

A small RAG application. You describe a ransomware incident, it finds the most relevant response notes and a local language model drafts a playbook, downloadable as DOCX or PDF.

**Tools:** Python, LangChain, Hugging Face (PyTorch), Streamlit.

## Run (PowerShell, inside this folder)

```powershell
py -3.12 -m venv .venv
```

```powershell
.\.venv\Scripts\python -m pip install -r requirements.txt
```

```powershell
.\.venv\Scripts\python -m streamlit run app.py
```

The first run downloads the two models. No API key is needed.

## Limitations
- The notes in `knowledge/` are short hand-written summaries, not the full MITRE ATT&CK or CISA material.
- The language model is very small, so drafts can be incomplete or wrong.
- There is no formal evaluation of output quality.
- It runs locally and is not deployed.
