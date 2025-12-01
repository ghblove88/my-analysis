from __future__ import annotations

from typing import Iterable

import pandas as pd


def parse_datetime(
    df: pd.DataFrame,
    columns: Iterable[str],
    utc: bool | None = None,
) -> pd.DataFrame:
    """
    批量将给定列转换为 datetime。
    """
    for col in columns:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], utc=utc, errors="coerce")
    return df


def fill_missing(
    df: pd.DataFrame,
    numeric_method: str = "ffill",
    categorical_value: str = "UNKNOWN",
) -> pd.DataFrame:
    """
    简单的缺失值填充策略：
    - 数值型: 使用前向填充或 0
    - 非数值型: 使用统一占位符
    """
    num_cols = df.select_dtypes(include="number").columns
    cat_cols = [c for c in df.columns if c not in num_cols]

    if numeric_method == "ffill":
        df[num_cols] = df[num_cols].ffill()
    elif numeric_method == "zero":
        df[num_cols] = df[num_cols].fillna(0)
    else:
        raise ValueError(f"不支持的 numeric_method: {numeric_method}")

    if cat_cols:
        df[cat_cols] = df[cat_cols].fillna(categorical_value)

    return df


