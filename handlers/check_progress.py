from aiogram import Router
from aiogram.types import Message
from aiogram.filters import Command

router = Router()

@router.message(Command("check_progress"))
async def check_progress(message: Message, profile_service,):
    profile = profile_service.get_user_profile(message.from_user.id)
    await message.answer(f"{profile.weight} {profile.height} {profile.age} {profile.city} {profile.activity_minutes}")