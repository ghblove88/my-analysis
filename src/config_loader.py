from __future__ import annotations

from pathlib import Path
from typing import Any, Dict

try:  # Python 3.11+
    import tomllib  # type: ignore[attr-defined]
except ModuleNotFoundError:  # Python < 3.11，使用 tomli 兼容
    import tomli as tomllib  # type: ignore[no-redef]


def load_db_config(config_path: str | Path | None = None) -> Dict[str, Any]:
    """
    读取数据库配置。

    优先顺序：
    1. 显式传入的 config_path
    2. 项目根目录下的 config/db_config.toml
    """
    if config_path is None:
        root = Path(__file__).resolve().parents[1]
        config_path = root / "config" / "db_config.toml"

    config_path = Path(config_path)
    if not config_path.exists():
        raise FileNotFoundError(f"数据库配置文件不存在: {config_path}")

    with config_path.open("rb") as f:
        data = tomllib.load(f)

    db_cfg = data.get("database")
    if not isinstance(db_cfg, dict):
        raise ValueError("配置文件中缺少 [database] 配置段")

    required_keys = ["driver", "host", "port", "user", "password", "database"]
    missing = [k for k in required_keys if k not in db_cfg]
    if missing:
        raise ValueError(f"数据库配置缺少字段: {', '.join(missing)}")

    return db_cfg


