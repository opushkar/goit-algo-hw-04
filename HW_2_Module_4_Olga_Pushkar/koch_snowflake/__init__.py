"""
Пакет для візуалізації фракталу «Сніжинка Коха».
"""

from .snowflake import draw_koch_snowflake
from .cli import get_recursion_order

__all__ = ["draw_koch_snowflake", "get_recursion_order"]
