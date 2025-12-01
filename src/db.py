from __future__ import annotations

from typing import Any

import sqlalchemy
from sqlalchemy.engine import Engine
from sqlalchemy.orm import sessionmaker, Session

from .config_loader import load_db_config


_ENGINE: Engine | None = None
_SessionFactory: sessionmaker | None = None


def get_engine(echo: bool = False) -> Engine:
    """懒加载 SQLAlchemy Engine。"""
    global _ENGINE
    if _ENGINE is None:
        cfg = load_db_config()
        driver = cfg["driver"]

        # 兼容 MySQL 使用 pymysql 驱动
        if driver == "mysql":
            sa_driver = "mysql+pymysql"
        else:
            sa_driver = driver
        if driver == "sqlite":
            url = sqlalchemy.URL.create(
                "sqlite",
                database=cfg["database"],
            )
        else:
            url = sqlalchemy.URL.create(
                sa_driver,
                username=cfg["user"],
                password=cfg["password"],
                host=cfg["host"],
                port=int(cfg["port"]),
                database=cfg["database"],
            )
        _ENGINE = sqlalchemy.create_engine(url, echo=echo, future=True)
    return _ENGINE


def get_session() -> Session:
    """获取一个新的数据库会话。"""
    global _SessionFactory
    if _SessionFactory is None:
        engine = get_engine()
        _SessionFactory = sessionmaker(bind=engine, autoflush=False, autocommit=False)
    return _SessionFactory()


def test_connection() -> dict[str, Any]:
    """
    简单连通性测试，返回数据库版本等基础信息。
    具体 SQL 可在后续根据业务修改。
    """
    engine = get_engine()
    with engine.connect() as conn:
        result = conn.execute(sqlalchemy.text("SELECT 1"))
        one = result.scalar_one()
    return {"ok": True, "result": one}


