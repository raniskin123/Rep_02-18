# Todo Form (XSS)

## Описание
В шаблоне task.text выводится без экранирования.

## Запуск
```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver 8041
```
Откройте http://127.0.0.1:8041/

Порт: 8041
Тема: XSS
