from aiogram import Bot, Dispatcher
from aiogram.types import BotCommand
import asyncio
from bot.scheduler.scheduler import init_scheduler, start_scheduler
from bot.cfg.config import Config
from bot.routers import start as start_router

cfg = Config()
bot = Bot(token=cfg.bot.token)
dp = Dispatcher()

dp.include_router(start_router.router)

async def main():
    init_scheduler()
    await start_scheduler()

    await bot.set_my_commands([
        BotCommand(command="start", description="Запустить бота")
    ])

    try:
        await dp.start_polling(bot)
    finally:
        await bot.session.close()

if __name__ == "__main__":
    asyncio.run(main())
