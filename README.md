Telegram Inventory Bot
Telegram-бот на Python, который выгружает данные инвентаризации из Google Sheets и отправляет их пользователю в виде текстовых файлов.

Возможности
Полная инвентаризация из Google-таблицы.
Инвентаризация за последний месяц.
Отправка сформированных .txt-файлов прямо в Telegram.
Вывод file_id отправленного документа.
Простое меню с кнопками после команды /start.

Стек
Python
pyTelegramBotAPI (telebot)
gspread
oauth2client
python-dotenv

Структура проекта
text
.
├── bot.py                         # основной файл бота
├── .env                           # токен бота, не коммитить
├── afanasiy-53d0fb279d07.json     # ключ сервисного аккаунта Google, не коммитить
├── README.md
├── requirements.txt
└── .gitignore
В текущем виде код ожидает файл с ключом Google по имени afanasiy-53d0fb279d07.json.
Если файл называется иначе, измени путь в строке:
ServiceAccountCredentials.from_json_keyfile_name(...).

Установка
Клонируй репозиторий:

bash
git clone https://github.com/USERNAME/REPOSITORY.git
cd REPOSITORY
Создай и активируй виртуальное окружение:

bash
python -m venv venv
Для Windows:

bash
venv\Scripts\activate
Для Linux/macOS:

bash
source venv/bin/activate
Установи зависимости:

bash
pip install pyTelegramBotAPI gspread oauth2client python-dotenv
Или, если есть requirements.txt:

bash
pip install -r requirements.txt
Настройка
1. Токен Telegram-бота
Создай в корне проекта файл .env:

env
BOT_TOKEN=твой_токен_от_BotFather
Код читает токен так:

python
dotenv.load_dotenv('.env')
bot = telebot.TeleBot(os.getenv('BOT_TOKEN'))

2. Доступ к Google Sheets
В проекте используется сервисный аккаунт Google.
Создай сервисный аккаунт в Google Cloud Console.
Включи Google Sheets API и Google Drive API.
Скачай JSON-ключ сервисного аккаунта.
Положи JSON-файл в корень проекта.
Открой Google-таблицу INVENI.
Дай доступ к таблице на email сервисного аккаунта из поля client_email в JSON-файле.

В текущем коде ожидается:

python
credentials = ServiceAccountCredentials.from_json_keyfile_name(
    'afanasiy-53d0fb279d07.json',
    scope
)
Также в таблице INVENI должны существовать листы:

List — для полной инвентаризации;

List2 — для инвентаризации за последний месяц.

Запуск
Переименуй файл с кодом в bot.py, если он называется иначе, и запусти:

bash
python bot.py
После запуска открой бота в Telegram, отправь команду /start и выбери нужное действие.

Использование
Отправь боту команду /start.
Появятся кнопки:
Полная Инвентаризация
Инвентаризация за последний месяц
Нажми нужную кнопку.
Нажми inline-кнопку Инвентаризация.
Бот сформирует .txt-файл и отправит его в чат.

Безопасность
Не загружай в GitHub:
.env;
JSON-ключ сервисного аккаунта Google;
сгенерированные файлы инвентаризации, если они содержат чувствительные данные.
Добавь в .gitignore:

gitignore
.env
afanasiy-*.json
__pycache__/
*.py[cod]
Полная_инвентаризация.txt
Инвентаризация за этот месяц.txt

Возможные улучшения
Вынести имя JSON-файла и названия листов в переменные окружения.
Добавить requirements.txt.
Улучшить обработку ошибок и логирование.
Добавить проверку наличия .env и JSON-файла при старте.
Сделать имена выходных файлов динамическими.
Добавить Dockerfile для запуска в контейнере.
