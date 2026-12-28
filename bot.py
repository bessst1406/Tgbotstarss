import asyncio
import os
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton, WebAppInfo

load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")
WEBAPP_URL = os.getenv("WEBAPP_URL")
if not TOKEN:
    raise RuntimeError("Set BOT_TOKEN in .env; never share it publicly.")

bot = Bot(TOKEN)
dp = Dispatcher()

@dp.message(CommandStart())
async def start(message: Message):
    text = (
        "✨ Добро пожаловать в GoldenStars!\n\n"
        "Открой демо-приложение и познакомься с интерфейсом. "
        "Сейчас используются только виртуальные демонстрационные данные."
    )
    if WEBAPP_URL and WEBAPP_URL.startswith("https://"):
        keyboard = InlineKeyboardMarkup(inline_keyboard=[[
            InlineKeyboardButton(text="⭐ Открыть GoldenStars", web_app=WebAppInfo(url=WEBAPP_URL))
        ]])
        await message.answer(text, reply_markup=keyboard)
    else:
        await message.answer(text + "\n\nMini App появится после настройки HTTPS-адреса WEBAPP_URL.")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
