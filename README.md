# Онлайн-магазин перевязочных материалов

## Стек
- **Backend:** Django 5.2 + Django REST Framework
- **Frontend:** React 19 + React Router
- **БД:** PostgreSQL

## Запуск

### База данных (два варианта)

**Вариант 1 — Docker:**
```bash
docker-compose up -d
```
PostgreSQL будет доступен на порту `5433`.

**Вариант 2 — Локальный PostgreSQL:**
Установите PostgreSQL, создайте базу данных и укажите параметры подключения в `backend/.env`.

### Backend
```bash
cd backend
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Linux/Mac
pip install -r requirements.txt
cp example.env .env          # отредактируйте при необходимости
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
- Сервер: http://127.0.0.1:8000/
- Админка: http://127.0.0.1:8000/admin/
- Swagger: http://127.0.0.1:8000/api/swagger/

### Frontend
```bash
cd frontend
npm install
cp example.env .env
npm start
```
- Приложение: http://127.0.0.1:3000/
