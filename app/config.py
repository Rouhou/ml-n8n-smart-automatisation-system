from dotenv import load_dotenv
import os

load_dotenv()

class Settings:
    PROJECT_NAME = "Smart Client Automation"
    DATABASE_URL = os.getenv("DATABASE_URL")
    API_VERSION = "v1"

settings = Settings()