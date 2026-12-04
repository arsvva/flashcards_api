from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

app = FastAPI(title="Flashcards API", description="Простое API для карточек")

from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], #Разрешаем всем
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Временная база данных в памяти
db = []

class Card(BaseModel):
    id: int
    question: str
    answer: str

@app.get("/cards", response_model=List[Card])
def get_cards():
    return db

@app.post("/cards", response_model=Card)
def create_card(card: Card):
    # Проверка на дубликат ID
    for c in db:
        if c.id == card.id:
            raise HTTPException(status_code=400, detail="Card with this ID already exists")
    db.append(card)
    return card

@app.get("/cards/{card_id}", response_model=Card)
def get_card(card_id: int):
    for c in db:
        if c.id == card_id:
            return c
    raise HTTPException(status_code=404, detail="Card not found")
