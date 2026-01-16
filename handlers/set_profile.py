from aiogram import Router
from aiogram.types import Message
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext

from states.profile import ProfileForm

router = Router()

@router.message(Command("set_profile"))
async def set_profile(message: Message, state: FSMContext):
    await message.answer("Введите ваш вес (в кг):")
    await state.set_state(ProfileForm.weight)

@router.message(ProfileForm.weight)
async def process_weight(message: Message, state: FSMContext):
    await state.update_data(weight=message.text)
    await message.answer("Введите ваш рост (в см):")
    await state.set_state(ProfileForm.height)

@router.message(ProfileForm.height)
async def process_height(message: Message, state: FSMContext):
    await state.update_data(height=message.text)
    await message.answer("Введите ваш возраст:")
    await state.set_state(ProfileForm.age)

@router.message(ProfileForm.age)
async def process_age(message: Message, state: FSMContext):
    await state.update_data(age=message.text)
    await message.answer("Сколько минут активности у вас в день?")
    await state.set_state(ProfileForm.activity)

@router.message(ProfileForm.activity)
async def process_activity(message: Message, state: FSMContext):
    await state.update_data(activity_minutes=message.text)
    await message.answer("В каком городе вы находитесь?")
    await state.set_state(ProfileForm.city)

@router.message(ProfileForm.city)
async def process_city(message: Message, state: FSMContext, profile_service,):
    await state.update_data(city=message.text)
    data = await state.get_data()
    profile_service.save_user_profile(message.from_user.id, data)
    await state.clear()
    await message.answer("Данные профиля успешно сохранены!")
