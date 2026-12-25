import json
import urllib.request

from ai.model import CRISIS, analyze as own_model

DAY_MOODS = ["Sunny", "Calm", "Tender", "Cloudy", "Stormy"]

PROMPT = """You read a diary entry and judge the mood of the WRITER ("I").
Other people's feelings are not the writer's mood.
Pick one "day" mood: Sunny (happy), Calm (peaceful or ordinary), Tender
(emotional, caring or lonely), Cloudy (sad or disappointed), Stormy (angry or
very stressed).
Give 1 to 4 detailed moods. Each reason starts with "You" and uses what the
writer wrote. Do not invent events. Do not use emojis.
Reply as JSON: {"day": "Sunny", "moods": [{"name": "Happy", "reason": "..."}],
"overall": "one or two sentences addressed to the writer"}"""


def ask(text):
    body = {
        "model": "llama3.2",
        "messages": [{"role": "system", "content": PROMPT},
                     {"role": "user", "content": text}],
        "format": "json",
        "stream": False,
        "options": {"temperature": 0.2},
    }
    request = urllib.request.Request(
        "http://localhost:11434/api/chat",
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(request, timeout=180) as response:
        return json.loads(json.load(response)["message"]["content"])


def analyze(text):
    if any(term in text.lower() for term in CRISIS):
        return own_model(text)
    try:
        answer = ask(text)
        reasons = [{"name": str(m["name"]), "reason": str(m["reason"])}
                   for m in answer["moods"]]
        day = answer["day"] if answer["day"] in DAY_MOODS else ""
        return {"day": day, "moods": [r["name"] for r in reasons],
                "reasons": reasons, "message": str(answer["overall"]),
                "parts": []}
    except (OSError, ValueError, KeyError, TypeError) as error:
        return {"moods": [], "parts": [],
                "message": f"Llama did not answer: {error}"}