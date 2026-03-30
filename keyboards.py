from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


def language_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="Русский", callback_data="lang:ru"),
                InlineKeyboardButton(text="English", callback_data="lang:en"),
            ]
        ]
    )


def main_menu_keyboard(lang: str) -> InlineKeyboardMarkup:
    labels = {
        "ru": {
            "services": "Услуги",
            "contact": "Связь",
            "payment": "Демо-оплата",
            "lang": "Сменить язык",
        },
        "en": {
            "services": "Services",
            "contact": "Contact",
            "payment": "Demo payment",
            "lang": "Change language",
        },
    }[lang]
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text=labels["services"], callback_data="menu:services")],
            [InlineKeyboardButton(text=labels["contact"], callback_data="menu:contact")],
            [InlineKeyboardButton(text=labels["payment"], callback_data="menu:payment")],
            [InlineKeyboardButton(text=labels["lang"], callback_data="menu:language")],
        ]
    )


def services_keyboard(lang: str) -> InlineKeyboardMarkup:
    services = {
        "ru": [
            ("Telegram-боты", "service:telegram_bots"),
            ("Автоматизация бизнеса", "service:automation"),
            ("Лендинги", "service:landing_pages"),
            ("MVP", "service:mvp"),
            ("Парсинг данных", "service:web_scraping"),
            ("⬅️ Назад", "back:main"),
        ],
        "en": [
            ("Telegram Bots", "service:telegram_bots"),
            ("Business Automation", "service:automation"),
            ("Landing Pages", "service:landing_pages"),
            ("MVP", "service:mvp"),
            ("Web Scraping", "service:web_scraping"),
            ("⬅️ Back", "back:main"),
        ],
    }[lang]
    return InlineKeyboardMarkup(
        inline_keyboard=[[InlineKeyboardButton(text=text, callback_data=data)] for text, data in services]
    )


def back_keyboard(lang: str) -> InlineKeyboardMarkup:
    text = "⬅️ Назад" if lang == "ru" else "⬅️ Back"
    return InlineKeyboardMarkup(
        inline_keyboard=[[InlineKeyboardButton(text=text, callback_data="back:main")]]
    )
