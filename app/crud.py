import os
from sqlalchemy.orm import Session

from . import models, schemas
from .auth import hash_password


# ==========================
# USER CRUD
# ==========================

def create_user(db: Session, user: schemas.UserCreate):
    db_user = models.User(
        username=user.username,
        email=user.email,
        hashed_password=hash_password(user.password),
        role="user"
    )

    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    return db_user


def get_user_by_username(db: Session, username: str):
    return (
        db.query(models.User)
        .filter(models.User.username == username)
        .first()
    )


def get_user_by_email(db: Session, email: str):
    return (
        db.query(models.User)
        .filter(models.User.email == email)
        .first()
    )


# ==========================
# DOCUMENT CRUD
# ==========================

def create_document(
    db: Session,
    filename: str,
    original_name: str,
    file_type: str,
    file_size: int,
    owner_id: int
):
    document = models.Document(
        filename=filename,
        original_name=original_name,
        file_type=file_type,
        file_size=file_size,
        owner_id=owner_id
    )

    db.add(document)
    db.commit()
    db.refresh(document)

    return document


def get_documents(db: Session):
    return db.query(models.Document).all()


def get_document(db: Session, document_id: int):
    return (
        db.query(models.Document)
        .filter(models.Document.id == document_id)
        .first()
    )


def get_user_documents(db: Session, owner_id: int):
    return (
        db.query(models.Document)
        .filter(models.Document.owner_id == owner_id)
        .all()
    )


def delete_document(db: Session, document_id: int):
    document = get_document(db, document_id)

    if document is None:
        return None

    # Delete file from uploads folder
    file_path = os.path.join("app", "uploads", document.filename)

    if os.path.exists(file_path):
        os.remove(file_path)

    db.delete(document)
    db.commit()

    return document