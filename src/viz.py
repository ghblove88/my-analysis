from __future__ import annotations

from pathlib import Path
from typing import Iterable

import matplotlib.pyplot as plt
import pandas as pd


def plot_time_series(
    df: pd.DataFrame,
    x: str,
    ys: Iterable[str],
    title: str | None = None,
    save_path: str | Path | None = None,
) -> None:
    """
    简单时间序列折线图。
    """
    plt.figure(figsize=(10, 4))
    for y in ys:
        if y in df.columns:
            plt.plot(df[x], df[y], label=y)

    plt.legend()
    plt.xlabel(x)
    plt.grid(True, alpha=0.3)
    if title:
        plt.title(title)

    if save_path is not None:
        save_path = Path(save_path)
        save_path.parent.mkdir(parents=True, exist_ok=True)
        plt.tight_layout()
        plt.savefig(save_path, dpi=150)
    else:
        plt.tight_layout()
        plt.show()


