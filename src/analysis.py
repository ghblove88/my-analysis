from __future__ import annotations

from typing import Iterable

import pandas as pd


def basic_describe(df: pd.DataFrame, columns: Iterable[str] | None = None) -> pd.DataFrame:
    """
    对指定列做基础统计描述。
    """
    if columns is not None:
        df = df[list(columns)]
    return df.describe().T


def calc_return(df: pd.DataFrame, price_col: str, group_col: str | None = None) -> pd.DataFrame:
    """
    根据价格列计算简单收益率。
    如果提供 group_col，则在组内计算。
    """
    df = df.copy()
    if group_col:
        df["ret"] = df.groupby(group_col)[price_col].pct_change()
    else:
        df["ret"] = df[price_col].pct_change()
    return df


