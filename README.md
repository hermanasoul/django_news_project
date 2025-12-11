# Новостной портал на Django

Веб-приложение для публикации новостей с использованием Django, SQLite и UV.

## 🚀 Особенности

- **Публикация новостей**: Зарегистрированные пользователи могут создавать и публиковать новости
- **Фильтрация**: Поиск новостей по заголовку и содержимому
- **Управление**: Авторы могут редактировать и удалять свои новости
- **Админ-панель**: Полный контроль над контентом через Django Admin
- **Аутентификация**: Система регистрации и входа для пользователей
- **Адаптивный дизайн**: Современный и отзывчивый интерфейс

## 🛠 Технологии

- **Backend**: Django 4.2, Python 3.8+
- **База данных**: SQLite (легко переключается на PostgreSQL/MySQL)
- **Package manager**: UV (современная альтернатива pip)
- **Фронтенд**: HTML5, CSS3 (встроенный в шаблоны)
- **Аутентификация**: Django Authentication System

## 📁 Структура проекта

django_news_project/
├── news/ # Основное приложение
│ ├── migrations/ # Миграции базы данных
│ ├── templates/news/ # Шаблоны приложения
│ ├── init.py
│ ├── admin.py # Настройка админки
│ ├── apps.py
│ ├── forms.py # Формы Django
│ ├── models.py # Модели данных
│ ├── tests.py
│ ├── urls.py # URL-маршруты приложения
│ └── views.py # Представления (Class-Based Views)
├── news_site/ # Проект Django
│ ├── init.py
│ ├── asgi.py
│ ├── settings.py # Настройки проекта
│ ├── urls.py # Основные URL-маршруты
│ └── wsgi.py
├── templates/ # Базовые шаблоны
│ └── base.html # Базовый шаблон с CSS
├── .env # Переменные окружения
├── .gitignore
├── db.sqlite3 # База данных SQLite
├── manage.py # Управление Django
├── pyproject.toml # Конфигурация UV
├── README.md # Документация
└── requirements.txt # Зависимости Python


## ⚡ Быстрый старт

### 1. Клонирование и настройка

```bash
# Клонируйте репозиторий
git clone <repository-url>
cd django_news_project

# Создайте виртуальное окружение с помощью UV
uv venv

# Активируйте виртуальное окружение
source .venv/bin/activate  # Linux/Mac
# .venv\Scripts\activate   # Windows

# Установите зависимости
uv pip install -r requirements.txt