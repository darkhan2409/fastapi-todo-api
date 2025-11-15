# TODO API

REST API для управления задачами на FastAPI и SQLite.

## Технологии

Python, FastAPI, SQLite, Pydantic

## Запуск

```bash
pip install fastapi uvicorn
uvicorn main:app --reload
```

Документация: http://127.0.0.1:8000/docs

- `POST /tasks` - создать задачу
- `GET /tasks` - получить все задачи
- `GET /tasks/{id}` - получить задачу
- `PATCH /tasks/{id}` - обновить задачу
- `DELETE /tasks/{id}` - удалить задачу

## Пример

```json
POST /tasks
{
    "title": "Купить продукты",
    "description": "Вечером после работы к 19:00",
    "status": "pending"
}
```
## Автор

Дархан Сеилбеков