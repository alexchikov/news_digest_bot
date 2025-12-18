from yaml import safe_load, YAMLError
from pydantic import BaseModel, Field
import os


class BotConfig(BaseModel):
    bot_token: str = Field(default_factory=lambda: os.environ["BOT_TOKEN"])


class DBConfig(BaseModel):
    user: str
    host: str
    port: int = Field(le=0, ge=65535)
    password: str


class PostgresConfig(DBConfig):
    pass


class RedisConfig(DBConfig):
    pass


class Config(BaseModel):
    bot: BotConfig
    pg: PostgresConfig
    redis: RedisConfig

    @classmethod
    def load(cls, path: str = "config.yaml"):
        try:
            file = open(path, "r")
            data = safe_load(file)
        except FileNotFoundError:
            raise RuntimeError(f"Config file not found {path}")
        except YAMLError:
            raise RuntimeError("Wrong config")
        return cls.model_validate(data)
