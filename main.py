import asyncio
from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message

TOKEN = "8946012436:AAE6GqM9M3oQLNHWGl1Cawc2cSEkL_Nw_QE"

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(CommandStart())
async def start(message: Message):
    await message.answer(
        "🔧 Техническое обслуживание! \n\n"
        "В данный момент проводятся технические работы.\n"
        "Пожалуйста, попробуйте зайти позже."
    )

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
