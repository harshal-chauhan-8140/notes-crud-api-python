from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query, status

from app.database import SessionDep
from app.models.notes import CreateNote, UpdateNote, Note
from app.services import notes as service

router = APIRouter(prefix="/notes", tags=["notes"])

def get_note_or_404(note_id: int, session: SessionDep) -> Note:
    note = service.get_note(session, note_id)

    if note is None:
        raise HTTPException(status_code=404, detail="Note not found")
    
    return note

NoteDep = Annotated[Note, Depends(get_note_or_404)]

@router.post("", response_model=Note, status_code=status.HTTP_201_CREATED)
def create_note(data: CreateNote, session: SessionDep):
    return service.create_note(session, data)

@router.get("", response_model=list[Note])
def get_notes(session: SessionDep):
    return service.get_notes(session)

@router.get("/{note_id}", response_model=Note)
def get_note(note: NoteDep, session: SessionDep):
    return note

@router.patch("/{note_id}", response_model=Note)
def update_note(note: NoteDep, data: UpdateNote, session: SessionDep):
    return service.update_note(session, note, data)

@router.delete("/{note_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_note(note: NoteDep, session: SessionDep) -> None:
    service.delete_note(session, note)