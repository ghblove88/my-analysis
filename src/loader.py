from __future__ import annotations

from typing import Any

import pandas as pd
from sqlalchemy.orm import Session

from .db import get_session


def load_table(table_name: str, session: Session | None = None, **read_sql_kwargs: Any) -> pd.DataFrame:
    """
    从数据库中读取整张表为 DataFrame。
    后续可根据业务改造成分页/按条件抽取。
    """
    close_session = False
    if session is None:
        session = get_session()
        close_session = True

    try:
        query = f"SELECT * FROM {table_name}"
        df = pd.read_sql(query, session.bind, **read_sql_kwargs)  # type: ignore[arg-type]
    finally:
        if close_session:
            session.close()

    return df


def load_by_sql(sql: str, session: Session | None = None, **read_sql_kwargs: Any) -> pd.DataFrame:
    """
    使用自定义 SQL 查询数据。
    """
    close_session = False
    if session is None:
        session = get_session()
        close_session = True

    try:
        df = pd.read_sql(sql, session.bind, **read_sql_kwargs)  # type: ignore[arg-type]
    finally:
        if close_session:
            session.close()

    return df


