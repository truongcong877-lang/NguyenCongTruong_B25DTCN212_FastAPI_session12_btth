from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

DB_URL = "mysql+pymysql://root:CongTruong2007@localhost:3306/learning_management"

engine = DB_URL

LocalSession = sessionmaker(
    autoflush = False,
    bind = engine,
    expire_on_commit = False
)

def get_db():
    db = LocalSession()
    try:
        yield db
    finally:
        db.close()