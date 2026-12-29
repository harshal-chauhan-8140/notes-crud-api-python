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