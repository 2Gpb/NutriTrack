from aiogram import Bot, Dispatcher
import asyncio

from middlewares.logging import LoggingMiddleware
from middlewares.services import ServicesMiddleware

from config import BOT_TOKEN
from handlers import setup_routers
from services.profile_service import ProfileService
from storage.user_storage import MemoryUserStorage

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

storage = MemoryUserStorage()
profile_service = ProfileService(storage)

dp.message.middleware(LoggingMiddleware())
dp.update.middleware(ServicesMiddleware(profile_service))
dp.include_router(setup_routers())

async def main():
    print("Бот запущен!")
    await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except Exception as e:
        print(e)