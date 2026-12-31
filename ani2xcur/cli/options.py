"""CLI 选项构造助手"""

import inspect
from typing import Any

import typer


_OPTION_SUPPORTS_RANGE_BOUNDS = "ge" in inspect.signature(typer.Option).parameters


def bounded_option(*args: str, help: str, ge: int, le: int | None = None) -> Any:
    """构造带有数值范围约束的 typer.Option。

    兼容 typer>=0.33.0 的 ge/le 参数与旧版本中的 min/max 参数。

    Args:
        *args (str): 传递给 typer.Option 的参数声明
        help (str): 选项的帮助信息
        ge (int): 允许的最小值
        le (int | None): 允许的最大值, 为 None 时不限制上限
    Returns:
        Any: 构造出的 typer.Option 信息对象
    """
    option_factory = getattr(typer, "Option")
    if _OPTION_SUPPORTS_RANGE_BOUNDS:
        return option_factory(*args, help=help, ge=ge, le=le)
    return option_factory(*args, help=help, min=ge, max=le)
