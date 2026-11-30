# test_case

## Реализовано

* **Задание 1.** Выполнено
* **Задание 2.** Выполнено
* **Задание 3.** Пропущено
* **Задание 4.** Выполнено
* **Задание 5.** Выполнено
* **Задание 6.** Инструкция 1
* **Задание 7.** Инструкция 2
* **Задание 8.** Commit
* **Задание 9.** Реализована сборка (пункты 1–5), без развертывания (пункты 6–8)
* **Задание 10.** Пропущено

---

## Инструкция 1. Эксплуатация CRUD API (`task_6`)

### 1. Установка зависимостей

Для Debian / Ubuntu:
```bash
sudo apt update
sudo apt install python3-fastapi python3-uvicorn
```
*(Для других ОС используйте соответствующий установщик пакетов)*

### 2. Запуск сервера
```bash
uvicorn main:app
```

### 3. Тестирование через Swagger UI
1. Откройте в браузере: `http://127.0.0.1:8000/docs`
2. Нажмите **Try it out** на методе `POST /users`
3. Вставьте JSON (указав `id` вручную):
   ```json
   {
     "id": 1,
     "name": "Пользователь",
     "email": "user@test.com"
   }
   ```
4. Нажмите **Execute**
5. Проверьте остальные методы (`GET`, `PUT`, `DELETE`) аналогичным способом

### 4. Тестирование через curl

**Создание пользователя:**
```bash
curl -X POST http://127.0.0.1:8000/users \
  -H "Content-Type: application/json" \
  -d '{"id": 1, "name": "Пользователь", "email": "user@test.com"}'
```

**Получение списка всех пользователей:**
```bash
curl http://127.0.0.1:8000/users
```

**Получение пользователя по id:**
```bash
curl http://127.0.0.1:8000/users/1
```

**Обновление данных пользователя:**
```bash
curl -X PUT http://127.0.0.1:8000/users/1 \
  -H "Content-Type: application/json" \
  -d '{"id": 1, "name": "Обновленный пользователь", "email": "user.new@test.com"}'
```

**Удаление пользователя:**
```bash
curl -X DELETE http://127.0.0.1:8000/users/1
```

---

## Инструкция 2. Аутентификация FastAPI (`task_7`)

### 1. Подготовка и запуск
1. Перейдите в директорию проекта:
   ```bash
   cd ~/test_case/task_7
   ```
2. Создайте виртуальное окружение:
   ```bash
   python3 -m venv venv
   ```
3. Активируйте виртуальное окружение (в терминале появится `(venv)`):
   ```bash
   source venv/bin/activate
   ```
4. Установите зависимости:
   ```bash
   pip install fastapi uvicorn pyjwt "passlib[bcrypt]" python-multipart
   ```
5. Запустите сервер:
   ```bash
   uvicorn main:app --reload
   ```

### 2. Тестирование через Swagger UI
1. Откройте в браузере: `http://127.0.0.1:8000/docs`
2. Выполните регистрацию: `POST /register` → **Try it out** → `{"username": "user", "password": "123456"}` → **Execute**
3. Выполните вход: `POST /login` → введите те же данные → **Execute** → скопируйте `token` из ответа
4. Нажмите кнопку **Authorize** справа сверху → вставьте токен → **Authorize** → **Close**
5. Проверьте доступ: `GET /protected` → **Try it out** → **Execute** → в ответе отобразится `"Привет, user!"`

### 3. Тестирование через curl

**Регистрация:**
```bash
curl -X POST http://127.0.0.1:8000/register \
  -H "Content-Type: application/json" \
  -d '{"username":"user","password":"123456"}'
```

**Логин (скопируйте токен из ответа):**
```bash
curl -X POST http://127.0.0.1:8000/login \
  -H "Content-Type: application/json" \
  -d '{"username":"user","password":"123456"}'
```

**Защищенный маршрут (подставьте свой токен вместо `YOUR_TOKEN`):**
```bash
curl http://127.0.0.1:8000/protected \
  -H "Authorization: Bearer YOUR_TOKEN"
```

**Выход из виртуального окружения:**
```bash
deactivate
```

---

## Sources
* [Модуль textwrap в Python](https://docs-python.ru/standart-library/modul-textwrap-python/)
* [CyberForum: Python для начинающих](https://www.cyberforum.ru/python-beginners/thread2720732.html)
* [Metanit: Создание и свойства DataFrame в Pandas](https://metanit.com/python/pandas/3.1.php)
* [Хабр: Создание собственного API на Python (FastAPI)](https://habr.com/ru/companies/amvera/articles/826196/)
* [Документация Pydantic](https://docs.pydantic.dev/)
