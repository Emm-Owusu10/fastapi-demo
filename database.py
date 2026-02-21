from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine
from urllib.parse import quote_plus

# Database credentials
DB_USER = "postgres"
DB_PASSWORD = "heart@123"
DB_HOST = "localhost"
DB_PORT = "5432"
DB_NAME = "fliptrack"

# Build connection string with encoded password
db_url = f"postgresql://{DB_USER}:{quote_plus(DB_PASSWORD)}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

engine = create_engine(db_url)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)