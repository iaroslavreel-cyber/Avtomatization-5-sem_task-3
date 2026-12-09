from enum import StrEnum


LOW_GLUCOSE_LIMIT = "4.5"
HIGH_GLUCOSE_LIMIT = "10.0"


class GlucoseLabel(StrEnum):
    LOW = "Низкий"
    NORMAL = "Норма"
    HIGH = "Высокий"
