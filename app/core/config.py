from  dotenv import load_dotenv
import os

load_dotenv()

class Settings:
    DB_URL = (
        f"postgresql://{os.getenv('DB_USER')}:"
        f"{os.getenv('DB_postgres')}@"
        f"{os.getenv('DB_localhost')}:"
        f"{os.getenv('DB_5432')}/"
        f"{os.getenv('DB_technical_test')}"
    )

    JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY")
    ALGORITHM: str = "HS256"
    JWT_EXPIRE_MINUTES = int(os.getenv("JWT_EXPIRE_MINUTES"))

settings = Settings()



