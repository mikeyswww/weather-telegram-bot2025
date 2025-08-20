import requests
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, ContextTypes, filters

# 🔑 Вставь сюда токен своего бота
TOKEN = "BOT_TOKEN"
# 🔑 Вставь сюда API-ключ OpenWeather
WEATHER_API_KEY = "Api token"

# Команда /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Привет! 🌤 Введи название города, и я скажу тебе погоду.")

# Функция для получения погоды
def get_weather(city: str) -> str:
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={WEATHER_API_KEY}&units=metric&lang=ru"
    response = requests.get(url)
    data = response.json()

    if data.get("cod") != 200:
        return "❌ Город не найден. Попробуй ещё раз."

    temp = data["main"]["temp"]
    desc = data["weather"][0]["description"]
    return f"🌍 Погода в {city}:\n🌡 Температура: {temp}°C\n☁ {desc.capitalize()}"

# Обработка сообщений (названия города)
async def weather(update: Update, context: ContextTypes.DEFAULT_TYPE):
    city = update.message.text
    weather_info = get_weather(city)
    await update.message.reply_text(weather_info)

def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, weather))

    app.run_polling()

if __name__ == "__main__":
    main()
