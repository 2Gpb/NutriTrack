from aiogram import Router
from aiogram.types import Message
from aiogram.filters import Command

router = Router()

@router.message(Command('start'))
async def start(message: Message):
    await message.answer("Добро пожаловать в NutriTrack")

@router.message()
async def handle_message(message: Message):
    await message.answer("Hello")

def setup_handlers(dp):
    dp.include_router(router)
