import sqlalchemy as sa
from datetime import datetime, UTC
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from typing import Optional
from dotenv import load_dotenv
from sqlalchemy.orm import sessionmaker
import os

load_dotenv()

DB_HOST=os.getenv('DB_HOST')
DB_PORT=os.getenv('DB_PORT')
DB_EXTERNAL_PORT=os.getenv('DB_EXTERNAL_PORT')
DB_USER=os.getenv('DB_USER')
DB_PASSWORD=os.getenv('DB_PASSWORD')
DB_NAME=os.getenv('DB_NAME')

URI = f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"


engine = sa.create_engine(URI)

class Base(DeclarativeBase):
    created_at: Mapped[datetime] = mapped_column(sa.DateTime(timezone=True), default=lambda: datetime.now(UTC))
    updated_at: Mapped[Optional[datetime]] = mapped_column(sa.DateTime(timezone=True), default=None, onupdate=lambda: datetime.now(UTC))

# Connect with that engine for every session created
Session = sessionmaker(bind=engine)

def get_db():
    db = Session()
    try:
        # to make it a generator function
        yield db
    finally:
        db.close()