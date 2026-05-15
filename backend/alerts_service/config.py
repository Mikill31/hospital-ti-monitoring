
class Config:
    SQLALCHEMY_DATABASE_URI = "postgresql+psycopg2://sebas:123456@localhost:5432/sanrafaelhospital_db"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    DEVICES_SERVICE_URL = "http://localhost:5002"
    METRICS_SERVICE_URL = "http://localhost:5004"
    USERS_SERVICE_URL = "http://localhost:5001"
    
    