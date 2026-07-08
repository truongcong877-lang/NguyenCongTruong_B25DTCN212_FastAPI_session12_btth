from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from database import Base, engine, get_db
from learning_sevices import get_all_documents, create_document, delete_document

from schemas import DocumentCreate

Base.metadata.create_all(bind=engine)

app = FastAPI()


@app.get("/documents")
def get_documents(db: Session = Depends(get_db)):
    return get_all_documents(db)


@app.post("/documents")
def create(document: DocumentCreate, db: Session = Depends(get_db)):
    return create_document(document, db)


@app.delete("/documents/{document_id}")
def delete(document_id: int, db: Session = Depends(get_db)):
    return delete_document(document_id, db)