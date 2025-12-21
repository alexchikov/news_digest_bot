from pydantic import BaseModel, Field
from pydantic_settings import BaseSettings
import os


class BotConfig(BaseModel):
    token: str = os.environ["BOT_TOKEN"]


class LinkConfig(BaseModel):
    bbc: str
    meduza: str
    lenta: str
    mt: str


class RedisConfig(BaseModel):
    user: str
    host: str
    port: int = Field(ge=0, le=65535)
    password: str


class Config(BaseSettings):
    bot: BotConfig
    redis: RedisConfig
    links: LinkConfig

    model_config = {
        "env_file": ".env.dev",
        "env_nested_delimiter": "_",
    }
