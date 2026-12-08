from functools import lru_cache
from pathlib import Path
from typing import Literal

from pydantic import Field, SecretStr, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
	model_config = SettingsConfigDict(
		env_file=".env",
		env_file_encoding="utf-8",
		case_sensitive=False,
		extra="ignore",
	)

	app_name: str = "AI Invoice Intelligence"
	app_env: Literal["development", "production"] = "development"
	debug: bool = True
	app_host: str = "0.0.0.0"
	app_port: int = Field(default=8000, ge=1, le=65535)

	database_url: str = Field(repr=False)
	redis_url: str = Field(repr=False)

	ai_provider: str = "openai"
	openai_api_key: SecretStr | None = Field(default=None, repr=False)
	openai_model: str = "gpt-4.1-mini"

	storage_type: str = "local"
	upload_dir: Path = Path("storage/invoices")
	max_upload_size_mb: int = Field(default=20, gt=0)

	max_retries: int = Field(default=3, ge=0)
	processing_timeout_seconds: int = Field(default=120, gt=0)

	ocr_engine: str = "tesseract"
	tesseract_path: str = "/usr/bin/tesseract"

	secret_key: SecretStr = Field(repr=False)
	allowed_extensions: str = "pdf"

	@model_validator(mode="after")
	def validate_production_settings(self) -> "Settings":
		if self.app_env == "production":
			if self.debug:
				raise ValueError("DEBUG must be false in production")
			secret = self.secret_key.get_secret_value()
			if len(secret) < 32 or any(
				marker in secret.lower()
				for marker in ("replace", "change-me", "your_", "example")
			):
				raise ValueError("SECRET_KEY must be a strong, unique value in production")
		return self


@lru_cache
def get_settings() -> Settings:
	return Settings()
