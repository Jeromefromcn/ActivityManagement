import redislite

REDIS_URL = "../../redis.db"


def get_redis_connection():
    with redislite.Redis(REDIS_URL) as connection:
        yield connection


def get_redis_connection_sync():
    return redislite.Redis(REDIS_URL)


def reset_redis():
    redislite.Redis(REDIS_URL).flushdb()
