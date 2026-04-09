from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
import json
import random
from datetime import date
from pathlib import Path

app = FastAPI(title="DeutschDaily API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

WORDS_PATH = Path(__file__).parent / "words.json"

def load_words():
    with open(WORDS_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

@app.get("/word/today")
def get_today_word():
    words = load_words()
    # Deterministic pick based on date so everyone gets the same word each day
    index = date.today().toordinal() % len(words)
    return words[index]

@app.get("/word/random")
def get_random_word(category: str = Query(None)):
    words = load_words()
    if category:
        words = [w for w in words if w["category"] == category]
    if not words:
        return {"error": "No words found for this category"}
    return random.choice(words)

@app.get("/words")
def get_all_words(category: str = Query(None)):
    words = load_words()
    if category:
        words = [w for w in words if w["category"] == category]
    return words

@app.get("/categories")
def get_categories():
    words = load_words()
    return list(set(w["category"] for w in words))
