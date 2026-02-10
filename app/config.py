# Configuration
class Config:
    SECRET_KEY = 'your_flask_secret_key_here'
    JWT_SECRET_KEY = 'this_is_a_very_secure_and_long_key_32+chars'  # at least 32 chars
    SQLALCHEMY_DATABASE_URI = 'sqlite:///db.sqlite3'
    SQLALCHEMY_TRACK_MODIFICATIONS = False