# ДЗ 5 - сервис постов и комментариев

Django-проект с PostgreSQL и Django REST Framework.
В работе реализована структура данных для пользователей, постов,
комментариев и лайков к постам и комментариям.

## Структура

```text
hw-5-django-project-1/
├── backend/
│   ├── config/                # Настройки Django и URL
│   ├── posts/                 # Приложение с моделями, админкой и тестами
│   │   └── migrations/
│   │       └── 0001_initial.py
│   └── manage.py
├── storage/
│   ├── Dockerfile
│   ├── start.sh
│   ├── init/01-schema.sql
│   └── README.md              # Структура хранилища и связи
├── .env.example
├── .gitignore
├── compose.yaml
├── requirements.txt
├── Makefile
└── README.md
```

## Запуск (Linux / WSL)

Требуются Python 3.12, pip, venv, GNU Make, Docker и Docker Compose v2.
Все команды выполняются из директории hw-5-django-project-1.

```bash
make setup
make run
```

make setup создаёт `.env` из шаблона, устанавливает зависимости в
виртуальное окружение, запускает PostgreSQL и применяет миграции.

Если порт 5432 занят, до запуска измените `POSTGRES_PORT` в `.env`
(например, на 5433). Этот порт используется и Django, и Docker Compose.
Значения из `.env.example` предназначены только для локальной разработки.

## Проверка работы

Создание администратора (в отдельном терминале):
```bash
make createsuperuser
```

После запуска сервера:
- Админка: http://127.0.0.1:8000/admin/
- Swagger UI: http://127.0.0.1:8000/api/swagger/
- OpenAPI-схема: http://127.0.0.1:8000/api/schema/
- Проверка доступности приложения: http://127.0.0.1:8000/api/health/

В админке доступны все пять моделей, включая пользователей и оба типа лайков.
Swagger отображает тестовый эндпоинт GET /api/health/. Его можно выполнить
через Try it out → Execute.

В ДЗ №5 реализована подготовка приложения, а REST CRUD и операции
постановки/снятия лайков оставлены для следующих этапов курса.
Редактировать записи текущих моделей уже можно через админку.

## Команды Makefile

| Команда | Назначение |
|---|---|
| make env | Создать локальную конфигурацию |
| make install_requirements | Установить зависимости |
| make freeze | Обновить requirements через pip freeze |
| make db-up / db-down | Запустить / остановить БД |
| make db-status / db-logs | Проверить статус / логи БД |
| make makemigrations | Сгенерировать миграции |
| make migrate | Применить миграции |
| make showmigrations | Посмотреть статус миграций |
| make check | Проверить конфигурацию и отсутствие несохранённых миграций |
| make test | Запустить тесты на PostgreSQL |
| make schema | Сгенерировать и проверить OpenAPI-схему |
| make createsuperuser | Создать администратора |
| make run | Запустить сервер |

Для повторного запуска после остановки достаточно `make db-up` и `make run`.
Остановка сервера: Ctrl+C. База останавливается командой `make db-down`;
данные в Docker-томе сохраняются.

## Соответствие критериям ДЗ №5

| Критерий | Реализация |
|---|---|
| Общая директория | hw-5-django-project-1 |
| Хранилище | storage/Dockerfile, start.sh, схема и описание |
| Django-проект и подключение БД | backend/config/settings.py, PostgreSQL через psycopg |
| Django-приложение | backend/posts |
| Модели | User, Post, Comment, PostLike, CommentLike |
| Админка | Зарегистрированы все модели |
| requirements | Зафиксированы версии через pip freeze |
| Makefile и миграции | Makefile, 0001_initial.py |
| Swagger | drf-spectacular, Swagger UI и OpenAPI |

## Тестирование

```bash
make check
make test
make schema
```

Тесты проверяют :  связи моделей, хеширование пароля, уникальность лайков,
каскадное удаление, регистрацию и страницы моделей в админке,
health-эндпоинт и работу OpenAPI/Swagger. Django создаёт временную тестовую
базу и удаляет её после завершения тестов.
