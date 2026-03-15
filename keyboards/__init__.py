# keyboards/__init__.py
from .main_menu import get_main_keyboard
from .contacts_kb import get_contacts_inline_keyboard, get_back_keyboard
from . import keys

__all__ = [
    "get_main_keyboard",
    "get_contacts_inline_keyboard",
    "get_back_keyboard",
    "keys"
]