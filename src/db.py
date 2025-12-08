from sqlalchemy import create_engine, URL
from sqlalchemy.orm import declarative_base, sessionmaker
from .config import Setting

url = URL.create(
    drivername='postgresql+psycopg2',
    username=Setting.DB_USER,
    password=Setting.DB_PASS,
    host=Setting.DB_HOST,
    port=Setting.DB_PORT,
    database=Setting.DB_NAME,
)
engine = create_engine(url=url)
Base = declarative_base()

def get_db():
    return sessionmaker(engine)()

