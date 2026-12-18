# Хранилище

PostgreSQL 16 запускается в Docker. Dockerfile наследует официальный образ,
init/01-schema.sql при первом запуске создаёт схему comments.
Имя базы, пользователь и пароль задаются в `.env` проекта. Данные хранятся
в именованном Docker-томе `postgres_data`.

## Логическая структура

| Таблица | Основные поля и связи |
|---|---|
| posts_user | id, username (уникальный), password (хеш), email; наследуется от AbstractUser |
| posts_post | id, author_id → User, title, content, created_at, updated_at |
| posts_comment | id, post_id → Post, author_id → User, content, created_at, updated_at |
| posts_postlike | id, user_id → User, post_id → Post, created_at; UNIQUE(user_id, post_id) |
| posts_commentlike | id, user_id → User, comment_id → Comment, created_at; UNIQUE(user_id, comment_id) |

Связи: User 1:N Post, User 1:N Comment, Post 1:N Comment.
Лайки связывают пользователя и пост либо комментарий. Удаление связанных
объектов через Django ORM каскадное. Повторный лайк запрещён ограничением
уникальности в БД.

Таблицы создаются миграциями Django, поэтому ручной SQL для их создания
не дублируется. Также Django создаёт служебные таблицы авторизации и сессий.

Запуск из корня проекта: `make db-up`. Остановка: `make db-down`
(данные сохраняются).
