"""底層：描述「元素在哪裡」"""
from dataclasses import dataclass


@dataclass(frozen=True)
class CoreLocator:
    name: str
    """給 log / 報告看的中文名稱"""
    xpath: str
    visible_only: bool = False
    """同一元素在 DOM 中有多份（例如桌機與手機版 header）時，只取看得到的那一個"""
