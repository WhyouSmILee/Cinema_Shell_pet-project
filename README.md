# CineShelf

Учебная фильмотека на Python 3.12 и Django 5.2.
Сейчас работает только первая страница каталога.

## Локальный запуск

1. Создать и активировать .venv.
2. Установить зависимости: python -m pip install -r requirements-dev.txt
3. Подготовить .env по .env.example и создать собственный SECRET_KEY.
4. Применить миграции: python manage.py migrate
5. Запустить: python manage.py runserver 127.0.0.1:8000

## Проверки

python manage.py check
python manage.py test
python -m ruff check .
python -m ruff format --check .

runserver предназначен для локальной разработки, не для production.