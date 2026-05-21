import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'super-secret-gym-key'
    # SQLALCHEMY_DATABASE_URI = 'sqlite:///gym.db'
    SQLALCHEMY_DATABASE_URI = 'mysql+pymysql://root:@localhost/gym'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Mail Settings
    MAIL_SERVER = 'smtp.gmail.com'
    MAIL_PORT = 465
    MAIL_USE_SSL = True
    MAIL_USERNAME = 'gymfitsporsalonu@gmail.com'
    MAIL_PASSWORD = 'niaxumephjvyxiwx'
    MAIL_DEFAULT_SENDER = 'gymfitsporsalonu@gmail.com'
