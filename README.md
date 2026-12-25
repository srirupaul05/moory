# Moory

A mood diary that runs on your own computer. Write about your day and Moory suggests the mood and explains why, with Mochi the diary cat for company.

## Images of our Moory

<img width="1470" height="837" alt="Screenshot 2026-12-25 at 12 32 16 PM" src="https://github.com/user-attachments/assets/a7990a38-7a42-47b2-bd5a-e3be28178742" />
<img width="1470" height="837" alt="Screenshot 2026-12-25 at 12 33 10 PM" src="https://github.com/user-attachments/assets/3f37e991-4987-48e8-b7b3-d326106ce0ab" />
<img width="269" height="304" alt="Screenshot 2026-12-25 at 12 33 48 PM" src="https://github.com/user-attachments/assets/dc438cb5-cafa-4d34-87c6-99819ac0afef" />
<img width="1470" height="835" alt="Screenshot 2026-12-25 at 12 34 13 PM" src="https://github.com/user-attachments/assets/c7c344aa-dbfc-43a0-97c7-9683e9e4992a" />

## Summary

Moory is a mood diary that runs on your own computer. You write about your day, and it suggests your mood (Sunny, Calm, Tender, Cloudy or Stormy) and explains why, using Llama 3.2 running locally through Ollama.

It includes a mood calendar, a seven-day mood history, search, favorites, a sticker book, a midnight mode and Mochi, an animated diary cat who leaves small messages.

Moory is built with HTML, CSS, JavaScript, Python and Flask, and was designed in Figma. Diary entries stay in your browser. Mood results can be wrong, and it is not a mental health tool.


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
