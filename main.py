import asyncio
import logging
from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import Message, CallbackQuery

from config import settings
from keyboards import language_keyboard, main_menu_keyboard, services_keyboard, back_keyboard
from texts import WELCOME, MAIN_MENU_TEXT, CONTACT_TEXT, PAYMENT_TEXT, SERVICE_TEXT

logging.basicConfig(level=logging.INFO)

bot = Bot(token=settings.bot_token)
dp = Dispatcher()
user_lang: dict[int, str] = {}


def get_lang(user_id: int) -> str:
    return user_lang.get(user_id, "ru")


@dp.message(CommandStart())
async def start_handler(message: Message):
    await message.answer(WELCOME["ru"], reply_markup=language_keyboard())


@dp.callback_query(F.data.startswith("lang:"))
async def language_handler(callback: CallbackQuery):
    lang = callback.data.split(":", 1)[1]
    user_lang[callback.from_user.id] = lang
    await callback.message.edit_text(MAIN_MENU_TEXT[lang], reply_markup=main_menu_keyboard(lang))
    await callback.answer()


@dp.callback_query(F.data == "menu:language")
async def menu_language_handler(callback: CallbackQuery):
    await callback.message.edit_text(WELCOME["ru"], reply_markup=language_keyboard())
    await callback.answer()


@dp.callback_query(F.data == "menu:services")
async def services_handler(callback: CallbackQuery):
    lang = get_lang(callback.from_user.id)
    text = "Выберите услугу." if lang == "ru" else "Choose a service."
    await callback.message.edit_text(text, reply_markup=services_keyboard(lang))
    await callback.answer()


@dp.callback_query(F.data == "menu:contact")
async def contact_handler(callback: CallbackQuery):
    lang = get_lang(callback.from_user.id)
    text = CONTACT_TEXT[lang].format(email=settings.contact_email, telegram=settings.contact_telegram)
    await callback.message.edit_text(text, reply_markup=back_keyboard(lang))
    await callback.answer()


@dp.callback_query(F.data == "menu:payment")
async def payment_handler(callback: CallbackQuery):
    lang = get_lang(callback.from_user.id)
    await callback.message.edit_text(PAYMENT_TEXT[lang], reply_markup=back_keyboard(lang))
    await callback.answer()


@dp.callback_query(F.data.startswith("service:"))
async def service_handler(callback: CallbackQuery):
    lang = get_lang(callback.from_user.id)
    key = callback.data.split(":", 1)[1]
    text = SERVICE_TEXT[key][lang]
    await callback.message.edit_text(text, reply_markup=back_keyboard(lang))
    await callback.answer()


@dp.callback_query(F.data == "back:main")
async def back_handler(callback: CallbackQuery):
    lang = get_lang(callback.from_user.id)
    await callback.message.edit_text(MAIN_MENU_TEXT[lang], reply_markup=main_menu_keyboard(lang))
    await callback.answer()


async def main():
    if not settings.bot_token:
        raise RuntimeError("BOT_TOKEN is not set in environment")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
