import os
import datetime
from cachelib.file import FileSystemCache
BASE_DIR = os.path.dirname(os.path.abspath(__file__))


class Config:
    DEBUG = False
    PERMANENT_SESSION_LIFETIME = datetime.timedelta(minutes=1)
    SESSION_TYPE = "cachelib"
    SESSION_CACHELIB = FileSystemCache(
        cache_dir=os.path.join(BASE_DIR, "sessions"),
        threshold=500,  # max stored sessions; beyond this, expired ones are deleted first, then those closest to expiring
    )


class DevelopmentConfig(Config):
    DEBUG = True


class TestingConfig(Config):
    DEBUG = True
