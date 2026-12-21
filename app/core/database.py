from pathlib import Path
from pydantic_settings import BaseSettings
from pydantic import ConfigDict

BASE_PATH = Path(__file__).resolve().parent.parent.parent


class Setting(BaseSettings):
    model_config = ConfigDict(env_file=BASE_PATH / ".env")
    DB_PATH = f"{BASE_PATH}/tweet.db"
    DB_NAME = "tweet.db"
    HOST = "localhost"
    PORT = 5432
    USER = str
    PASS = str


setting = Setting()