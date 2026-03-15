# Бот-визитка компании

## Установка
1. Клонируйте репозиторий.
2. Создайте виртуальное окружение: `python -m venv .venv`
3. Активируйте его:
   - Windows: `.venv\Scripts\activate`
   - Linux/Mac: `source .venv/bin/activate`
4. Установите зависимости: `pip install -r requirements.txt`
5. Скопируйте `.env.example` в `.env` и заполните своими данными (токен бота, координаты и т.д.).
6. Запустите бота: `python main.py`

## Структура
- `config.py`: Настройки и переменные окружения.
- `handlers/`: Логика ответов бота.
- `keyboards/`: Макеты клавиатур.
- `main.py`: Точка входа.