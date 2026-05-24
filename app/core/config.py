import os

class Settings:
    PORT: int = int(os.getenv("PORT", 3011))
    MONGO_URI: str = os.getenv("MONGO_URI", "mongodb://localhost:27017/")
    MONGO_DB_NAME: str = os.getenv("MONGO_DB_NAME", "StreamingDB_Interaction")

settings = Settings()
