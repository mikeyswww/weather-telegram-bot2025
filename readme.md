# 🌤 Telegram Weather Bot

Простой Telegram-бот на Python, который показывает текущую погоду в любом городе.  
Данные берутся с [OpenWeather API](https://openweathermap.org/api).

---

## 🚀 Возможности
- Получение текущей температуры и описания погоды.
- Поддержка разных городов мира.
- Ответы на русском языке.Установи зависимости:

pip install -r requirements.txt


Создай файл config.py или просто вставь свои токены в код:

TOKEN = "YOUR_TELEGRAM_BOT_TOKEN"
WEATHER_API_KEY = "YOUR_OPENWEATHER_API_KEY"


Запусти бота:

python weather_bot.py


---

## 🛠 Используемые технологии
- [python-telegram-bot](https://python-telegram-bot.org/) — библиотека для работы с Telegram Bot API.
- [Requests](https://docs.python-requests.org/) — для запросов к OpenWeather API.
- Python 3.9+.

---

## ⚙️ Установка и запуск

1. Клонируй репозиторий:
   ```bash
   git clone https://github.com/username/weather-bot.git
   cd weather-bot
