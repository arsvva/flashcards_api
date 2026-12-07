from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List

app = FastAPI(title="Flashcards API", description="Простое API для карточек")

# Настройка CORS: разрешаем запросы с твоего сайта на GitHub Pages и с localhost
origins = [
    "https://arsvva.github.io",
    "http://localhost:5173",
    "http://localhost:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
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
    # Если база пустая, вернется пустой список [], а не ошибка 404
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
