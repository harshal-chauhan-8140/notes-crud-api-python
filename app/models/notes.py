from sqlmodel import SQLModel, Field

class BaseNote(SQLModel):
    title: str = Field(min_length=10, max_length=50)
    note: str = Field(min_length=10, max_length=255)

class Note(BaseNote, table=True):
    id: int | None = Field(primary_key=True, default=None)

class CreateNote(BaseNote):
    pass

class UpdateNote(SQLModel):
    title: str | None = Field(min_length=10, max_length=50, default=None)
    note: str | None = Field(min_length=10, max_length=255, default=None)