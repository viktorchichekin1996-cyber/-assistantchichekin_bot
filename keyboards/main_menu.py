# keyboards/main_menu.py
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from .keys import KEY_ABOUT, KEY_SERVICES, KEY_CONTACTS

def get_main_keyboard() -> ReplyKeyboardMarkup:
    """
    Возвращает главное меню бота.
    Структура:
    [Обо мне] [Услуги]
    [Контакты]
    """
    kb = [
        [KeyboardButton(text=KEY_ABOUT), KeyboardButton(text=KEY_SERVICES)],
        [KeyboardButton(text=KEY_CONTACTS)]
    ]
    
    return ReplyKeyboardMarkup(
        keyboard=kb,
        resize_keyboard=True,
        one_time_keyboard=False,
        input_field_placeholder="Выберите раздел:"
    )