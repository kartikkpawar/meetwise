from datetime import datetime, timezone
from sqlmodel import SQLModel, Field, Relationship
from nanoid import generate
from uuid import UUID, uuid4

def utc_now():
    return datetime.now(timezone.utc)

class Meeting(SQLModel, table=True):
    id: int | None = Field(primary_key=True,default_factory=generate)
    title: str
    meeting_url: str
    status: str = "scheduled"
    user_id: int = Field(
      foreign_key="user.id"
    )

    user: User = Relationship(
      back_populates="meetings"
    )
    
    created_at: datetime = Field(default_factory=utc_now)
    updated_at: datetime = Field(
        default_factory=utc_now,
        sa_column_kwargs={"onupdate": utc_now}
    )

    
class User(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)

    clerk_user_id: str = Field(
        unique=True,
        index=True
    )

    email: str = Field(index=True)
    name: str | None = None
    avatar_url: str | None = None

    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )
    meetings: list["Meeting"] = Relationship(back_populates="user")