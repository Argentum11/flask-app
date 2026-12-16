import os
import datetime

class Config:
    DEBUG = False
    SECRET_KEY = os.environ["SECRET_KEY"]
    PERMANENT_SESSION_LIFETIME = datetime.timedelta(minutes=1)


class DevelopmentConfig(Config):
    DEBUG = True

class TestingConfig(Config):
    DEBUG = True