import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URL")
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    DEVICES_SERVICE_URL = "http://localhost:5002"
    METRICS_SERVICE_URL = "http://localhost:5004"
    USERS_SERVICE_URL = "http://localhost:5001"
    
    