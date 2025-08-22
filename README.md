Real-time новостная лента на aiohttp и WebSocket
Это учебный проект, демонстрирующий создание простого real-time веб-приложения с использованием Python, библиотеки aiohttp и технологии WebSocket.

Функционал
Бэкенд (server.py):

Создает асинхронный веб-сервер на aiohttp.

Управляет WebSocket-соединениями для рассылки сообщений в реальном времени.

Имеет эндпоинт POST /news для приема новых новостей от внешних сервисов.

Поддерживает "живое" соединение с помощью ping-pong сообщений.

Корректно обрабатывает кириллицу (UTF-8).

Фронтенд (index.html):

Простая HTML-страница с JavaScript.

Устанавливает WebSocket-соединение с сервером.

Отображает полученные новости вверху списка без перезагрузки страницы.

Технологии
Python 3

aiohttp

WebSocket

HTML / CSS / JavaScript (Vanilla)

Как запустить проект
Клонируйте репозиторий:

git clone <URL вашего репозитория>

Установите зависимости:

pip install aiohttp

Запустите сервер:

python server.py

Откройте клиент:
Откройте в браузере адрес http://localhost:8080.

Отправьте тестовую новость (из нового окна терминала):

# Для PowerShell (Windows)
$body = @{ message = "Это тестовая новость." } | ConvertTo-Json -Compress
Invoke-WebRequest -Uri http://localhost:8080/news -Method POST -ContentType "application/json; charset=utf-8" -Body $body
