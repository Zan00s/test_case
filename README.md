# test_case
https://docs-python.ru/standart-library/modul-textwrap-python/
https://skillbox.ru/media/code/chto-takoe-kortezhi-v-python-i-kak-ikh-ispolzovat/
https://www.cyberforum.ru/python-beginners/thread2720732.html
https://metanit.com/python/pandas/3.1.php
https://habr.com/ru/companies/amvera/articles/826196/
https://docs.pydantic.dev/



## Инструкция по эксплуатации CRUD API task_6

## 1. Установка зависимостей 

Для Debian / Ubuntu:
sudo apt update

sudo apt install python3-fastapi python3-uvicorn


Для других ОС используйте соответствующий установщик пакетов


## 2. Запуск сервера 

uvicorn main:app

## 3. Swagger UI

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
