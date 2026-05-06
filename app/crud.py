from sqlalchemy.orm import Session
from sqlalchemy import or_

from app import models, schemas


def create_note(db: Session, note: schemas.NoteCreate):

    db_note = models.Note(
        title=note.title,
        content=note.content,
        tags=",".join(note.tags)
    )

    db.add(db_note)
    db.commit()
    db.refresh(db_note)

    return format_note(db_note)


def format_note(note):

    note.tags = note.tags.split(",") if note.tags else []

    return note


def get_notes(
    db: Session,
    skip: int = 0,
    limit: int = 10
):

    notes = db.query(models.Note)\
        .offset(skip)\
        .limit(limit)\
        .all()

    return [format_note(note) for note in notes]


def get_note(
    db: Session,
    note_id: int
):

    note = db.query(models.Note)\
        .filter(models.Note.id == note_id)\
        .first()

    if note:
        return format_note(note)

    return None


def update_note(
    db: Session,
    note_id: int,
    updated_note: schemas.NoteUpdate
):

    note = db.query(models.Note)\
        .filter(models.Note.id == note_id)\
        .first()

    if not note:
        return None

    note.title = updated_note.title
    note.content = updated_note.content
    note.tags = ",".join(updated_note.tags)

    if updated_note.archived is not None:
        note.archived = updated_note.archived

    db.commit()
    db.refresh(note)

    return format_note(note)


def archive_note(
    db: Session,
    note_id: int
):

    note = db.query(models.Note)\
        .filter(models.Note.id == note_id)\
        .first()

    if not note:
        return None

    note.archived = True

    db.commit()
    db.refresh(note)

    return format_note(note)


def delete_note(
    db: Session,
    note_id: int
):

    note = db.query(models.Note)\
        .filter(models.Note.id == note_id)\
        .first()

    if not note:
        return None

    db.delete(note)
    db.commit()

    return note


def search_notes(
    db: Session,
    query: str
):

    notes = db.query(models.Note).filter(
        or_(
            models.Note.title.contains(query),
            models.Note.content.contains(query),
            models.Note.tags.contains(query)
        )
    ).all()

    return [format_note(note) for note in notes]