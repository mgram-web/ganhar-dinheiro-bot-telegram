"""Ganhe dinheiro com seu bot do Telegram — bot.py (aiogram 3 + MGRAM). Run: BOT_TOKEN=... MGRAM_API_KEY=... python bot.py"""
import asyncio
import os

from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import Message

from mgram_gate import MgramClient, MgramGate

bot = Bot(os.environ["BOT_TOKEN"])
dp = Dispatcher()
# chave: @mgram → My resources → seu bot → Tasks API for your bot users → API key and docs
mgram = MgramClient(os.environ["MGRAM_API_KEY"])
gate = MgramGate(mgram)
gate.setup(dp)  # tarefas de patrocinadores antes da resposta


@dp.message(CommandStart())
async def start(message: Message) -> None:
    await message.answer("Oi! Me mande um link que eu resolvo.")


@dp.message(F.text)
async def handle(message: Message) -> None:
    await message.answer(f"Pronto: {message.text}")
    await gate.show_ad(message)  # um anúncio após a resposta útil


async def main() -> None:
    try:
        await dp.start_polling(bot)
    finally:
        await mgram.close()


if __name__ == "__main__":
    asyncio.run(main())
