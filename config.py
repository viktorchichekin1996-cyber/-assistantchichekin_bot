import os
from typing import List
from pydantic_settings import BaseSettings
from dotenv import load_dotenv

# Загрузка .env файла
load_dotenv()

class Settings(BaseSettings):
    # Bot
    BOT_TOKEN: str
    
    # Company Info
    COMPANY_NAME: str
    COMPANY_DESCRIPTION: str
    SERVICES_LIST: str
    
    # Contacts
    CONTACT_PHONE: str
    CONTACT_WEBSITE: str
    
    # New Social Links
    TELEGRAM_USERNAME: str
    VKONTAKTE_LINK: str
    
    # Admin & Future Extensions (Reserved)
    ADMIN_IDS: str
    DATABASE_URL: str | None = None
    SECRET_KEY: str | None = None
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    UPLOAD_DIR: str = "./uploads"
    MAX_FILE_SIZE: int = 10 * 1024 * 1024

    class Config:
        env_file = ".env"
        case_sensitive = True

    @property
    def admin_ids_list(self) -> List[int]:
        """Преобразует строку ID администраторов в список целых чисел."""
        if not self.ADMIN_IDS:
            return []
        try:
            return [int(x.strip()) for x in self.ADMIN_IDS.split(",")]
        except ValueError:
            return []

# Глобальный экземпляр настроек
settings = Settings()