# Blog Platform

Веб-приложение для ведения блога с REST API и современным фронтендом на React.

## Функциональность

### Бэкенд
- ✅ Хранение данных в PostgreSQL
- ✅ Миграции с Alembic
- ✅ Контейнеризация с Docker
- ✅ CRUD-операции для всех сущностей
- ✅ Валидация входных данных и обработка ошибок
- ✅ Авторизация и контроль доступа (JWT)
- ✅ Пагинация и фильтрация постов и пользователей
- ✅ Кэширование с Redis
- ✅ Полнотекстовый поиск постов
- ✅ Ролевая система контроля доступа (user, admin)
- ✅ Тестирование (unit и интеграционные тесты)
- ✅ Развёртывание на сервере

### Фронтенд
- ✅ Регистрация, аутентификация и страницы регистрации и входа
- ✅ Страница профиля пользователя с возможностью редактирования
- ✅ Главная страница с лентой постов
- ✅ Страница создания поста
- ✅ Поиск постов по заголовку и тексту
- ✅ Поиск пользователей
- ✅ Оценка и комментарии к посту
- ✅ Сохранение и просмотр избранных постов
- ✅ Валидация данных форм
- ✅ Обработка серверных ошибок
- ✅ Тестирование (unit и компонентные тесты)

## Технологии

### Бэкенд
- FastAPI
- SQLAlchemy
- PostgreSQL
- Redis
- Alembic
- Pydantic
- JWT

### Фронтенд
- React 18
- TypeScript
- React Router
- TanStack Query
- Vite
- Vitest

## 🚀 Быстрый старт (для переноса на другой компьютер)

### Способ 1: Через Docker (рекомендуется)

1. **Скопируйте всю папку проекта** на другой компьютер
2. **Установите Docker Desktop** (если еще не установлен): https://www.docker.com/products/docker-desktop/
3. **Откройте папку проекта в терминале** и выполните:
   ```powershell
   docker compose up -d
   ```
4. **Подождите 1-2 минуты** и откройте в браузере:
   - **Фронтенд (блог)**: http://localhost:3000
   - **Бэкенд API**: http://localhost:8000
   - **Документация**: http://localhost:8000/docs

**Подробная инструкция**: см. файл [INSTALL.md](INSTALL.md)

### Способ 2: Без Docker

См. подробную инструкцию в файле [INSTALL.md](INSTALL.md)

### Локальная установка

#### Бэкенд

1. Установите зависимости:
```bash
pip install -r requirements.txt
```

2. Создайте файл `.env`:
```env
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/blogdb
REDIS_URL=redis://localhost:6379/0
SECRET_KEY=your-secret-key-change-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

3. Запустите PostgreSQL и Redis

4. Примените миграции:
```bash
alembic upgrade head
```

5. Запустите сервер:
```bash
uvicorn app.main:app --reload
```

#### Фронтенд

1. Перейдите в директорию frontend:
```bash
cd frontend
```

2. Установите зависимости:
```bash
npm install
```

3. Запустите dev сервер:
```bash
npm run dev
```

## Тестирование

### Бэкенд

```bash
pytest tests/ -v
```

### Фронтенд

```bash
cd frontend
npm test
```

## Структура проекта

```
.
├── app/
│   ├── core/           # Конфигурация, безопасность, кэш
│   ├── database/       # Модели БД и подключение
│   ├── models/         # Pydantic модели
│   ├── routes/         # API роуты
│   ├── services/       # Бизнес-логика
│   └── main.py         # Точка входа
├── frontend/           # React приложение
├── tests/              # Тесты бэкенда
├── alembic/            # Миграции
├── docker-compose.yml  # Docker конфигурация
└── requirements.txt    # Python зависимости
```

## API Endpoints

### Аутентификация
- `POST /api/auth/register` - Регистрация
- `POST /api/auth/login` - Вход

### Пользователи
- `GET /api/users` - Список пользователей
- `GET /api/users/{id}` - Получить пользователя
- `PUT /api/users/{id}` - Обновить пользователя
- `DELETE /api/users/{id}` - Удалить пользователя

### Посты
- `GET /api/posts` - Список постов
- `GET /api/posts/{id}` - Получить пост
- `POST /api/posts` - Создать пост
- `PUT /api/posts/{id}` - Обновить пост
- `DELETE /api/posts/{id}` - Удалить пост
- `GET /api/posts/search/fulltext?q=query` - Поиск постов

### Комментарии
- `GET /api/comments/post/{post_id}` - Комментарии к посту
- `POST /api/comments` - Создать комментарий
- `PUT /api/comments/{id}` - Обновить комментарий
- `DELETE /api/comments/{id}` - Удалить комментарий

### Оценки
- `POST /api/ratings` - Оценить пост
- `DELETE /api/ratings/post/{post_id}` - Удалить оценку

### Избранное
- `GET /api/favorites` - Список избранного
- `POST /api/favorites/post/{post_id}` - Добавить в избранное
- `DELETE /api/favorites/post/{post_id}` - Удалить из избранного

## Развёртывание

Приложение готово к развёртыванию на сервере с использованием Docker Compose. Для production используйте переменные окружения из `.env.example` и настройте секретный ключ.
