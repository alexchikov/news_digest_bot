from aiogram import Bot, Dispatcher
import asyncio
from bot.cfg.config import Config as cfg

cfg.load()
bot = Bot(token=cfg.bot.bot_token)
dp = Dispatcher()


async def main():
    await dp.start_polling(bot)


if __name__ == '__main__':
    asyncio.run(main())