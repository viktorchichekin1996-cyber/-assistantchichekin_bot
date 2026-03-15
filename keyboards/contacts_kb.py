# keyboards/contacts_kb.py
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from .keys import LINK_TELEGRAM, LINK_VK, KEY_BACK

def get_contacts_inline_keyboard(tg_username: str, vk_link: str) -> InlineKeyboardMarkup:
    """
    Возвращает клавиатуру со ссылками на контакты (Telegram и VK).
    Кнопки 'Сайт' и 'Позвонить' удалены.
    
    :param tg_username: Никнейм в Telegram (без @)
    :param vk_link: Ссылка на профиль или группу ВКонтакте
    """
    buttons = []
    
    # Кнопка Telegram
    tg_url = f"https://t.me/{tg_username}"
    buttons.append([InlineKeyboardButton(text=LINK_TELEGRAM, url=tg_url)])
    
    # Кнопка ВКонтакте
    buttons.append([InlineKeyboardButton(text=LINK_VK, url=vk_link)])
    
    # Кнопка Назад
    buttons.append([InlineKeyboardButton(text=KEY_BACK, callback_data="go_back_main")])
    
    return InlineKeyboardMarkup(inline_keyboard=buttons)

def get_back_keyboard() -> InlineKeyboardMarkup:
    """Простая клавиатура только с кнопкой 'Назад'."""
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text=KEY_BACK, callback_data="go_back_main")]
    ])