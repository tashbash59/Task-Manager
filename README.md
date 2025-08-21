# Task Manager API

API для управления задачами с CRUD операциями, построенное на FastAPI.

## Функциональность

- Создание, чтение, обновление и удаление задач
- Статусы задач: created, in_progress, completed
- Валидация данных
- Swagger документация
- Полное покрытие тестами

## Установка

1. Установите зависимости:
pip install -r requirements.txt
2. Запуск приложения:
python run.py
API документация будет доступна по адресу: http://localhost:8000/docs
3. Запуск тестов:
pytest tests/ -v