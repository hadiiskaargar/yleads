"""
Event types used to decouple scraping pipeline from consumers.
"""
from enum import Enum, auto

class Events(Enum):
    DATA = auto()
    ERROR = auto()
    END = auto()
    METRICS = auto()
