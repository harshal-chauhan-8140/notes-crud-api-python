# Notes CRUD API

## Explanation video

https://github.com/user-attachments/assets/32e6e6a9-7311-45de-9de6-d330cad7d972

## What can we do?



- Create a note with a title and text: `POST /notes`
- Read all notes or a single note: `GET /notes` and `GET /notes/{note_id}`
- Update or delete a note: `PATCH /notes/{note_id}` and `DELETE /notes/{note_id}`

## What we used

- Python 3.12+ and uv
- FastAPI and Pydantic
- SQLModel
- SQLite (database)
