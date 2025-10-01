
from __future__ import annotations
from pydantic import BaseModel, Field
from typing import Optional
import tomllib
import os
from pathlib import Path

class Settings(BaseModel):
    source_api_key: str = Field(default="", validation_alias="SRC_LANGSMITH_API_KEY")
    source_base_url: str = Field(default="", validation_alias="SRC_LANGSMITH_BASE_URL")
    target_api_key: str = Field(default="", validation_alias="DST_LANGSMITH_API_KEY")
    target_base_url: str = Field(default="", validation_alias="DST_LANGSMITH_BASE_URL")
    project: Optional[str] = None
    since: Optional[str] = None
    until: Optional[str] = None
    batch: int = 500
    dry_run: bool = False

    @classmethod
    def load(cls, config_path: str | None = None) -> "Settings":
        # Load precedence: env > toml file > defaults
        data = {}
        if config_path is None:
            default_path = Path("smithbridge.toml")
            if default_path.exists():
                config_path = str(default_path)
        if config_path and Path(config_path).exists():
            with open(config_path, "rb") as f:
                toml_data = tomllib.load(f)
                data.update(toml_data.get("smithbridge", {}))
        # env overlay
        for k in [
            "SRC_LANGSMITH_API_KEY",
            "SRC_LANGSMITH_BASE_URL",
            "DST_LANGSMITH_API_KEY",
            "DST_LANGSMITH_BASE_URL",
        ]:
            if os.getenv(k):
                data[k] = os.getenv(k)
        return cls.model_validate(data)
