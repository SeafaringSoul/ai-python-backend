from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    SUPABASE_URL: str
    SUPABASE_KEY: str
    OPENAI_API_KEY: str
    INTERNAL_TOKEN: str = ""
    PORT: int = 8000
    APP_ENV: str = "development"

    class Config:
        env_file = ".env"


settings = Settings()
