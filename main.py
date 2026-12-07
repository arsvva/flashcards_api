from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware # Убедись, что импорт есть
from pydantic import BaseModel
from typing import List

app = FastAPI(title="Flashcards API", description="Простое API для карточек")

# Настройка CORS: разрешаем запросы с твоего сайта на GitHub Pages и с localhost
origins = [
    "https://arsvva.github.io",  # Твой сайт на GitHub Pages
    "http://localhost:5173",      # Для локальной разработки
    "http://localhost:3000",      # На всякий случай
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,       # Разрешаем только эти адреса
    allow_credentials=True,
    allow_methods=["*"],         # Разрешаем все методы (GET, POST и т.д.)
    allow_headers=["*"],         # Разрешаем все заголовки
)
