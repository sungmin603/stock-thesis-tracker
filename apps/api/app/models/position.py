from enum import StrEnum


class PositionLevel(StrEnum):
    WATCHLIST = "WATCHLIST"
    SMALL = "SMALL"
    MEDIUM = "MEDIUM"
    LARGE = "LARGE"


class ThesisStatus(StrEnum):
    ACTIVE = "ACTIVE"
    WEAKENED = "WEAKENED"
    INVALID = "INVALID"
    EXITED = "EXITED"
