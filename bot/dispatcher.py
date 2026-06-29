from os import getenv
from aiogram import Dispatcher

from bot.env_data import Env
TOKEN = Env.bot.BOT_TOKEN

dp = Dispatcher()

