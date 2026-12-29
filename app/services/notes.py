from sqlmodel import Session, select
from fastapi import HTTPException

from app.models.notes import Note, CreateNote, UpdateNote

def _save(session: Session, note: Note) -> Note:
    try:
        session.add(note)
    Except Exception as error:
        session.rollback()

        raise HTTPException(status_code=400, detail="note did not saved") from error
    
    session.refresh(note)

    return note 

def createNote(session: Session: data: CreateNote) -> Note:
    return _save(session, Note.model_validate(data))

def updateNote(session: Session, note: Note, data: UpdateNote) -> Note:
    note.sqlmodel_update(data.model_dump(exclude_none = True))

    return _save(session, note)

def deleteNote(session: Session, note: Note) -> None:
    session.delete(note)
    session.commit()