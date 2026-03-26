

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-ea86ef7c9e714088aa0f20d4ea97d84c-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzQ1MTg4NTEsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQyOTkwLWJlMDEtN2M1Ni1hYjQ0LTRiZjkzOGMyZDczZiJdfSwicnciOnsibnMiOlsiMDE5ZDI5OTAtYmUwMS03YzU2LWFiNDQtNGJmOTM4YzJkNzNmIl19fSwicmlkIjoiZWI3Zjc5ZTAtZmFkYi00ZDVhLTkyYWYtNTVjZDk5NDM2OWM0In0.h-V_IDPj59f9OyvvOgqtgGJiaRHhwDe6KY9nV6zmLAHtEBTgWPfY7rJZEBSHgEeoL2k8GlU-B1MYrmhWf0NlDw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

