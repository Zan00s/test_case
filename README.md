# test_case

Реализовано:

Задание 1.
Задание 2.
Задание 3 пропущено
Задание 4. 
Задание 5.
Задание 6. Инструкция 1
Задание 7. Инструкция2
Задание 8 (commit)
Задание 9. Реализована сборка (пункты 1-5), без развертывания(6-8)
Задание 10 пропущено 


## Инструкция 1. Эксплуатация CRUD API task_6

1. Установка зависимостей 

Для Debian / Ubuntu:

sudo apt update
sudo apt install python3-fastapi python3-uvicorn


Для других ОС используйте соответствующий установщик пакетов


2. Запуск сервера 

uvicorn main:app

3. Swagger UI

Откройте в браузере: http://127.0.0.1:8000/docs

Нажмите Try it out на методе POST /users

Вставьте JSON (указав id вручную):
Пример:   { "id": 1, "name": "Пользователь", "email": "user@test.com" }

Нажмите Execute
Проверьте остальные методы (GET, PUT, DELETE) аналогичным способом

##Тестирование через curl

Создание пользователя:
Пример:
curl -X POST http://127.0.0.1:8000/users \
  -H "Content-Type: application/json" \
  -d '{"id": 1, "name": "Пользователь", "email": "user@test.com"}'
  
Получение списка всех пользователей:
curl http://127.0.0.1:8000/users
  
Получение пользователя по id:
curl http://127.0.0.1:8000/users/1

Обновление данных пользователя:
Пример:
curl -X PUT http://127.0.0.1:8000/users/1 \
  -H "Content-Type: application/json" \
  -d '{"id": 1, "name": "Обновленный пользователь", "email": "user.new@test.com"}'
  
  
Удаление:
curl -X DELETE http://127.0.0.1:8000/users/1


Инструкция 2. Аутентификация fastapi

1. cd ~/test_case/task_7

2. python3 -m venv venv

3. source venv/bin/activate
    В терминале появится (venv)
    
4. pip install fastapi uvicorn pyjwt "passlib[bcrypt]" python-multipart
  
5. uvicorn main:app --reload

### Тестирование через Swagger:
    
Откройте в браузере http://127.0.0.1:8000/docs

    POST /register → Try it out → {"username": "user", "password": "123456"} → Execute
    POST /login → те же данные → Execute → скопируй token из ответа
    Кнопка Authorize справа сверху → вставь токен → Authorize → Close
    GET /protected → Try it out → Execute → увидишь "Привет, user!"

### curl

Регистрация:
curl -X POST http://127.0.0.1:8000/register -H "Content-Type: application/json" -d '{"username":"user","password":"123456"}'
Логин (скопируй токен из ответа):
curl -X POST http://127.0.0.1:8000/login -H "Content-Type: application/json" -d '{"username":"user","password":"123456"}'
Защищённый маршрут (вставь свой токен вместо YOUR_TOKEN):
curl http://127.0.0.1:8000/protected -H "Authorization: Bearer YOUR_TOKEN"

    Выход из venv:
    deactivate



Sourses:
https://docs-python.ru/standart-library/modul-textwrap-python/
https://www.cyberforum.ru/python-beginners/thread2720732.html
https://metanit.com/python/pandas/3.1.php
https://habr.com/ru/companies/amvera/articles/826196/
https://docs.pydantic.dev/
