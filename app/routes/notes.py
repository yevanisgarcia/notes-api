from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app import crud, schemas

router = APIRouter()


def get_db():

    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()


@router.post(
    "/notes",
    response_model=schemas.NoteResponse
)
def create_note(
    note: schemas.NoteCreate,
    db: Session = Depends(get_db)
):

    return crud.create_note(db, note)


@router.get(
    "/notes",
    response_model=list[schemas.NoteResponse]
)
def get_notes(
    skip: int = 0,
    limit: int = 10,
    db: Session = Depends(get_db)
):

    return crud.get_notes(
        db,
        skip,
        limit
    )


@router.get(
    "/notes/search",
    response_model=list[schemas.NoteResponse]
)
def search_notes(
    q: str,
    db: Session = Depends(get_db)
):

    return crud.search_notes(db, q)


@router.get(
    "/notes/{note_id}",
    response_model=schemas.NoteResponse
)
def get_note(
    note_id: int,
    db: Session = Depends(get_db)
):

    note = crud.get_note(db, note_id)

    if not note:
        raise HTTPException(
            status_code=404,
            detail="Note not found"
        )

    return note


@router.put(
    "/notes/{note_id}",
    response_model=schemas.NoteResponse
)
def update_note(
    note_id: int,
    updated_note: schemas.NoteUpdate,
    db: Session = Depends(get_db)
):

    note = crud.update_note(
        db,
        note_id,
        updated_note
    )

    if not note:
        raise HTTPException(
            status_code=404,
            detail="Note not found"
        )

    return note


@router.patch(
    "/notes/{note_id}/archive",
    response_model=schemas.NoteResponse
)
def archive_note(
    note_id: int,
    db: Session = Depends(get_db)
):

    note = crud.archive_note(
        db,
        note_id
    )

    if not note:
        raise HTTPException(
            status_code=404,
            detail="Note not found"
        )

    return note


@router.delete("/notes/{note_id}")
def delete_note(
    note_id: int,
    db: Session = Depends(get_db)
):

    note = crud.delete_note(
        db,
        note_id
    )

    if not note:
        raise HTTPException(
            status_code=404,
            detail="Note not found"
        )

    return {
        "message": "Note deleted"
    }