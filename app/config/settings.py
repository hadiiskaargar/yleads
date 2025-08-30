from pydantic_settings import BaseSettings
from pydantic import Field

class Settings(BaseSettings):
    HEADLESS: bool = Field(default=False, description="Run browser headless")
    TIMEOUT_MS: int = Field(default=20000, description="Navigation timeout (ms)")
    SLEEP_BETWEEN_MS: int = Field(default=2500, description="Base sleep (ms)")
    MAX_PAGES: int = Field(default=3, description="Safety page limit per query")
    YELP_API_KEY: str | None = None

    # Persisted cookies/session (Playwright storage state)
    STORAGE_STATE_PATH: str = Field(default="state.json", description="Path to storage state file")
    USE_STORAGE_STATE: bool = Field(default=True, description="Load storage state if present")

    # Optional proxy (match geo to target if possible, e.g., US for New York)
    PROXY_SERVER: str | None = Field(default=None, description="e.g. http://host:port")
    PROXY_USERNAME: str | None = None
    PROXY_PASSWORD: str | None = None

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

settings = Settings()
