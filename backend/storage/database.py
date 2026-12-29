from sqlmodel import  create_engine, Session
from utils.config import settings

from dotenv import load_dotenv

load_dotenv()
engine = create_engine(settings.DATABASE_URL)

def get_db():
  with Session(engine) as session:
    yield session