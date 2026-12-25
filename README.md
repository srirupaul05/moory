# Moory

A mood diary. Write about your day and Moory suggests the mood and explains why, with Mochi the diary cat for company.

## Run it

1. Install [Ollama](https://ollama.com/download), open it, then run `ollama pull llama3.2`.
2. In the project folder:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python backend/app.py
```

3. Open http://localhost:8000

## Folders

- `frontend/`: the page
- `ui/`: styles, scripts and Mochi artwork
- `backend/`: Flask server
- `ai/`: Llama mood reading, plus our own scikit-learn model

## Notes

- Diary entries are stored in your browser only and are not encrypted.
- Mood results are AI suggestions and can be wrong. This is not a medical or mental health tool.
- The mood explanations come from Llama 3.2. Our own model was trained on our sentences and the Kaggle "Emotions dataset for NLP" by praveengovi.
