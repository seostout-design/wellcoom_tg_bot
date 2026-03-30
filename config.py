from dataclasses import dataclass
from os import getenv
from dotenv import load_dotenv

load_dotenv()


@dataclass
class Settings:
    bot_token: str = getenv("BOT_TOKEN", "")
    contact_email: str = getenv("CONTACT_EMAIL", "seostout@gmail.com")
    contact_telegram: str = getenv("CONTACT_TELEGRAM", "@johnfeals")


settings = Settings()
