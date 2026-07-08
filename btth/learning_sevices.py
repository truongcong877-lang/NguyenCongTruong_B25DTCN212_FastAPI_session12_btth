from fastapi import HTTPException
from sqlalchemy.orm import Session

from models import LearningModel 
from schemas import DocumentCreate


def get_all_documents(db: Session):
    return db.query(LearningModel).all()


def create_document(document: DocumentCreate, db: Session):

    new_document = LearningModel(
        title=document.title,
        subject=document.subject,
        document_type=document.document_type,
        file_url=document.file_url
    )

    db.add(new_document)
    db.commit()
    db.refresh(new_document)

    return new_document


def delete_document(document_id: int, db: Session):

    document = db.query(LearningModel).filter(LearningModel.id == document_id).first()

    if document is None:
        raise HTTPException(
            status_code=404,
            detail="Document not found"
        )

    db.delete(document)
    db.commit()

    return {"message": "Delete document successfully"}