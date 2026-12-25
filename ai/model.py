import os
import random
import re

import joblib

HERE = os.path.dirname(os.path.abspath(__file__))
model = joblib.load(os.path.join(HERE, "model.joblib"))
vectorizer = model[0]
classifier = model[1]
NAMES = vectorizer.get_feature_names_out()

FILLER = {"the", "to", "my", "me", "was", "am", "is", "and", "of", "in",
          "on", "today", "yesterday", "honestly", "college"}

MESSAGES = {
    "Rejected": "Being turned down hurts, but it does not decide your worth.",
    "Disappointed": "It is okay to feel let down when you hoped for more.",
    "Lonely": "Try messaging one person you trust, even just to say hi.",
    "Stressed": "Pick one small task first and take a short break after it.",
    "Happy": "Good to hear. Notice what made today go well.",
    "Neutral": "Sounds like a regular day.",
}

MOTIVATION = {
    "Rejected": [
        "One no is not the end of your story.",
        "Your value did not change today.",
        "It took courage to put yourself out there.",
        "The right people will be glad to have you.",
        "Give yourself time. This feeling will soften.",
        "Not being chosen once does not make you unworthy.",
        "You are more than one person's answer.",
        "Every try teaches you something.",
        "Be as kind to yourself as you would be to a friend.",
        "Another door can open when you are ready.",
        "Rejection is something that happened, not who you are.",
        "You were brave enough to ask. That counts.",
        "Keep your heart open, at your own pace.",
        "There is plenty of good ahead of you.",
        "Spend today with something that makes you feel like yourself.",
        "Someone else's choice cannot erase your strengths.",
        "You can feel hurt and still move forward.",
        "Many good chances come after a no.",
        "You deserve people who choose you gladly.",
        "Take it slow. You are doing okay.",
    ],
    "Disappointed": [
        "A setback is a chance to try again with more experience.",
        "One bad result does not define your ability.",
        "Your effort still counts, even when the outcome hurts.",
        "Rest first, then look at what you can change.",
        "Progress is rarely a straight line.",
        "You know more now than you did before.",
        "A bad day is not a bad life.",
        "Try one small improvement next time.",
        "It is fine to feel this and then begin again.",
        "Missing once does not mean missing forever.",
        "Your next attempt starts from experience, not from zero.",
        "Some plans change and still lead somewhere good.",
        "Be patient with your own growth.",
        "Look for one thing that did go right.",
        "You can want more and still be proud of trying.",
        "Mistakes are information you can use.",
        "Tomorrow gives you a fresh start.",
        "Strong people feel let down too.",
        "Adjust the plan, keep the goal.",
        "You are still in the game.",
    ],
    "Lonely": [
        "Good connections take time.",
        "Reaching out first is a brave start.",
        "Feeling alone does not mean you are unwanted.",
        "A short message can restart a friendship.",
        "Someone else may be waiting for a hello too.",
        "You are worth getting to know.",
        "Join one activity where people share your interest.",
        "Call a family member, even for five minutes.",
        "Friendships often begin with small talk.",
        "This quiet phase will not last forever.",
        "Sit near people today, even without talking much.",
        "Your company has value, including to yourself.",
        "Ask a classmate how their day went.",
        "One real friend can matter more than a crowd.",
        "Be gentle with yourself while you find your people.",
        "A walk outside can make the day feel less closed in.",
        "It is okay to say you would like some company.",
        "New people can still enter your life.",
        "Small, regular contact builds closeness.",
        "You belong somewhere, even if you are still finding it.",
    ],
    "Stressed": [
        "You do not have to do it all at once.",
        "One step is enough for now.",
        "Take three slow breaths before you begin.",
        "Write the tasks down so your head can rest.",
        "Start with the easiest one to build momentum.",
        "Done is often better than perfect.",
        "Drink some water and stretch for a minute.",
        "Asking for help is a smart move.",
        "Work for 25 minutes, then pause for 5.",
        "Sleep is part of the work too.",
        "Focus on what you can control today.",
        "You have handled hard weeks before.",
        "Put your phone away for one short session.",
        "Break the big task into tiny ones.",
        "A calm ten minutes can save an anxious hour.",
        "Your marks are not your whole worth.",
        "Finish one thing and tick it off.",
        "It is fine to say no to extra work.",
        "Progress counts, even when it is small.",
        "This deadline will pass.",
    ],
    "Happy": [
        "Carry this energy into tomorrow.",
        "Enjoy the moment, you earned it.",
        "Share the good news with someone.",
        "Small wins deserve to be celebrated.",
        "Remember this feeling for harder days.",
        "Keep doing what is working.",
        "Your joy can brighten someone else's day.",
        "Write down one thing you are grateful for.",
        "Use this spark to start something new.",
        "Be proud of how far you have come.",
        "Thank someone who helped make it happen.",
        "Good days are worth slowing down for.",
        "Let yourself enjoy it fully.",
        "You are building something good.",
        "Capture this memory somehow.",
        "Spread a little kindness while you feel light.",
        "Effort and good moments often go together.",
        "Keep that smile going.",
        "Here is to more days like this.",
        "You deserve this happiness.",
    ],
    "Neutral": [
        "Small steps on ordinary days add up.",
        "A calm day is a good time to plan.",
        "Try learning one new thing today.",
        "Quiet days give you room to rest.",
        "Check in with a friend while you have time.",
        "Ten minutes on a goal is a fine start.",
        "Notice one pleasant thing around you.",
        "Consistency often beats intensity.",
        "Tidy one small space.",
        "Go for a short walk.",
        "Read a few pages of something you like.",
        "Make time for a hobby.",
        "Set one simple target for tomorrow.",
        "Steady is a good way to be.",
        "Drink water and look after yourself.",
        "Use the calm to finish a small task.",
        "Ordinary days build strong habits.",
        "Try something slightly different today.",
        "Give yourself credit for showing up.",
        "Tomorrow can start from here.",
    ],
}

CRISIS = ("suicide", "kill myself", "end my life", "want to die", "self harm",
          "hurt myself")


def analyze_sentence(sentence):
    vector = vectorizer.transform([sentence])
    probabilities = classifier.predict_proba(vector)[0]
    best = probabilities.argmax()
    confidence = float(probabilities[best])

    if vector.nnz == 0 or confidence < 0.3:
        return {"sentence": sentence, "mood": "Unsure",
                "confidence": round(confidence * 100), "words": []}

    weights = classifier.coef_[best]
    scores = [(NAMES[i], float(vector[0, i] * weights[i]))
              for i in vector.indices]
    scores = [(w, s) for w, s in scores if s > 0 and w not in FILLER]
    scores.sort(key=lambda item: item[1], reverse=True)

    return {
        "sentence": sentence,
        "mood": str(classifier.classes_[best]),
        "confidence": min(round(confidence * 100), 99),
        "words": [{"word": w, "weight": round(s, 2)} for w, s in scores[:3]],
    }


def build_message(moods):
    if not moods:
        return "I could not read the mood clearly. Tell me a bit more."

    hard = [m for m in moods if m not in ("Happy", "Neutral")]
    chosen = hard or (["Happy"] if "Happy" in moods else ["Neutral"])

    message = " ".join(
        f"{MESSAGES[m]} {random.choice(MOTIVATION[m])}" for m in chosen
    )
    if hard and "Happy" in moods:
        message = "Your day had a good part and a hard part. " + message
    return message


def analyze(text):
    lowered = text.lower()
    if any(term in lowered for term in CRISIS):
        return {
            "moods": [], "parts": [],
            "message": "You deserve real support right now. Please call "
                       "Tele-MANAS on 14416 (India) or 112 in an emergency, "
                       "and tell someone near you.",
        }

    sentences = [s.strip() for s in re.split(r"[.!?\n]+|\bbut\b", lowered)]
    parts = [analyze_sentence(s) for s in sentences if s]
    found = list(dict.fromkeys(
        p["mood"] for p in parts if p["mood"] != "Unsure"
    ))
    moods = [m for m in found if m != "Neutral"]

    return {"moods": moods, "parts": parts, "message": build_message(found)}