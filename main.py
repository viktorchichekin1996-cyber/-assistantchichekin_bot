# main.py
import asyncio
import logging
from aiogram import Bot, Dispatcher
from config import settings
from handlers.main import router as main_router  # Импортируем роутер

logging.basicConfig(level=logging.INFO)

bot = Bot(token=settings.BOT_TOKEN)
dp = Dispatcher()

async def main():
    try:
        # Регистрируем роутер с основными хендлерами
        dp.include_router(main_router)
        
        me = await bot.get_me()
        logging.info(f"Бот успешно запущен: @{me.username}")
        
        # Убираем меню при старте (опционально, чтобы сбросить старое меню у пользователей)
        # await bot.set_my_commands([]) 
        
        await dp.start_polling(bot)
    except Exception as e:
        logging.error(f"Ошибка при запуске: {e}")
    finally:
        await bot.session.close()

if __name__ == "__main__":
    asyncio.run(main())