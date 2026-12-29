from sqlmodel import Session, select
from fastapi import HTTPException

from app.models.notes import Note, CreateNote, UpdateNote

def _save(session: Session, note: Note) -> Note:
    try:
        session.add(note)
    except Exception as error:
        session.rollback()

        raise HTTPException(status_code=400, detail="note did not saved") from error
    
    session.commit()
    session.refresh(note)

    return note 

def get_note(session: Session, note_id: int) -> Note | None:
    return session.get(Note, note_id)

def get_notes(session: Session) -> list[Note] | None:
    return session.exec(select(Note)).all()

def create_note(session: Session, data: CreateNote) -> Note:
    return _save(session, Note.model_validate(data))

def update_note(session: Session, note: Note, data: UpdateNote) -> Note:
    note.sqlmodel_update(data.model_dump(exclude_none = True))

    return _save(session, note)

def delete_note(session: Session, note: Note) -> None:
    session.delete(note)
    session.commit()