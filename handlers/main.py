# handlers/main.py
import logging
from aiogram import Router, F
from aiogram.types import Message
from config import settings
from keyboards import get_main_keyboard, get_contacts_inline_keyboard, get_back_keyboard
from keyboards.keys import KEY_ABOUT, KEY_SERVICES, KEY_CONTACTS, KEY_BACK

# Инициализация роутера
router = Router()

@router.message(F.text == "/start")
async def cmd_start(message: Message):
    """Обработчик команды /start."""
    text = (
        f"👋 Здравствуйте!\n\n"
        f"Добро пожаловать. Это бот-визитка <b>{settings.COMPANY_NAME}</b>."
    )
    await message.answer(
        text=text,
        reply_markup=get_main_keyboard(),
        parse_mode="HTML"
    )
    logging.info(f"Пользователь {message.from_user.id} запустил бота.")

@router.message(F.text == KEY_ABOUT)
async def show_about(message: Message):
    """Обработчик раздела «Обо мне»."""
    text = f"<b>👤 {settings.COMPANY_NAME}</b>\n\n{settings.COMPANY_DESCRIPTION}"
    
    await message.answer(
        text=text,
        reply_markup=get_back_keyboard(),
        parse_mode="HTML"
    )

@router.message(F.text == KEY_SERVICES)
async def show_services(message: Message):
    """Обработчик раздела «Услуги»."""
    services_list = [s.strip() for s in settings.SERVICES_LIST.split(",") if s.strip()]
    
    if not services_list:
        services_text = "Список услуг временно отсутствует."
    else:
        services_text = "\n".join([f"▫️ {service}" for service in services_list])
    
    text = f"<b>🛠 Мои услуги:</b>\n\n{services_text}"
    
    await message.answer(
        text=text,
        reply_markup=get_back_keyboard(),
        parse_mode="HTML"
    )

@router.message(F.text == KEY_CONTACTS)
async def show_contacts(message: Message):
    """Обработчик раздела «Контакты»."""
    text = (
        f"<b>📞 Свяжитесь со мной</b>\n\n"
        f"Я всегда открыт для обсуждения новых проектов.\n\n"
        f"Мой телефон: <code>{settings.CONTACT_PHONE}</code> (нажмите, чтобы скопировать)\n\n"
        f"Или напишите мне в мессенджеры:"
    )
    
    await message.answer(
        text=text,
        reply_markup=get_contacts_inline_keyboard(
            tg_username=settings.TELEGRAM_USERNAME,
            vk_link=settings.VKONTAKTE_LINK
            # Сайт и телефон больше не передаются в клавиатуру
        ),
        parse_mode="HTML"
    )

@router.message(F.text == KEY_BACK)
async def go_back(message: Message):
    """Обработчик кнопки «Назад» - возвращает в главное меню."""
    text = "Главное меню:"
    await message.answer(
        text=text,
        reply_markup=get_main_keyboard()
    )