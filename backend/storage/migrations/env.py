from sqlmodel import SQLModel
from storage import models
from storage.database import engine

target_metadata = SQLModel.metadata