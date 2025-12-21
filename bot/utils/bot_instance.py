from aiogram import Bot
from aiogram.client.bot import DefaultBotProperties
from bot.cfg.config import Config
import os


cfg = Config()
bot = Bot(token=os.environ["BOT_TOKEN"],
          default=DefaultBotProperties(parse_mode="HTML"))