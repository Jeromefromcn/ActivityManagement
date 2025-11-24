import enum


class UserTypeEnum(enum.Enum):
    SYSTEM = 0
    FACILITATOR = 1
    STUDENT = 2


class EventTypeEnum(enum.Enum):
    ONE_TO_ONE_SESSION = 0
    WORKSHOP = 1
    ENGLISH_CORNER = 2
    BOARD_GAME_DAY = 3
    MOVIE_DAY = 4
    SCRIPT_READING_GROUP = 5
    BOOK_CLUB = 6


class AttendanceStatusEnum(enum.Enum):
    PENDING = 0
    ATTENDED = 1
    NO_SHOW = 2
