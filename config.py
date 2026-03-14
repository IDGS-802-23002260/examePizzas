class DevelopmentConfig:
    DEBUG = True
    SECRET_KEY = 'devkey'

    SQLALCHEMY_DATABASE_URI = 'mysql+pymysql://root:admin@localhost/examePizzas'
    SQLALCHEMY_TRACK_MODIFICATIONS = False