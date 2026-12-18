# Diplom_2
# Diplom_2 — автотесты API для Stellar Burgers

Автотесты для API сервиса [Stellar Burgers](https://stellarburgers.education-services.ru/).
Документация API: [Api-Stellar_Burgers.pdf](https://code.s3.yandex.net/qa-automation-engineer/python-full/diploma/Api-Stellar_Burgers.pdf).

## Стек

- Python 3
- pytest — запуск тестов
- requests — HTTP-запросы к API
- allure-pytest — отчёт Allure

## Структура проекта

| Файл / папка | Назначение |
|---|---|
| `config.py` | адреса эндпоинтов |
| `helpers.py` | методы для запросов к API и генерация случайных данных пользователя |
| `conftest.py` | фикстуры: создание пользователя, токен, список ингредиентов; после теста созданный пользователь удаляется |
| `tests/test_create_user.py` | тесты создания пользователя |
| `tests/test_login_user.py` | тесты логина |
| `tests/test_create_order.py` | тесты создания заказа |
| `requirements.txt` | зависимости |

## Что покрыто тестами

### Создание пользователя (`POST /api/auth/register`)
- создание уникального пользователя;
- создание пользователя, который уже зарегистрирован;
- создание пользователя без одного из обязательных полей (`email`, `password`, `name`) — параметризованный тест.

### Логин пользователя (`POST /api/auth/login`)
- вход под существующим пользователем;
- вход с неверным логином и паролем.

### Создание заказа (`POST /api/orders`)
- с авторизацией и с ингредиентами;
- без авторизации;
- без ингредиентов;
- с неверным хешем ингредиента.

Данные для каждого теста создаются заново и после теста удаляются (`DELETE /api/auth/user`), поэтому тесты независимы друг от друга и их можно запускать повторно.

## Как запустить

1. Создать и активировать виртуальное окружение:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate        # Windows
   source .venv/bin/activate     # Mac / Linux
   ```
2. Установить зависимости:
   ```bash
   pip install -r requirements.txt
   ```
3. Запустить тесты:
   ```bash
   pytest -v --alluredir=allure_results
   ```

## Отчёт Allure

```bash
allure generate allure_results -o allure_report --clean
allure open allure_report
```
