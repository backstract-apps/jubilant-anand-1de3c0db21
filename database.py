

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-d86ab99700314d66ad1958d1201c5280-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzUxMjgyODYsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ0ZGUzLWY2MDEtNzYzZi1hY2NlLTk1ZDI5NzhiMDUyMSJdfSwicnciOnsibnMiOlsiMDE5ZDRkZTMtZjYwMS03NjNmLWFjY2UtOTVkMjk3OGIwNTIxIl19fSwicmlkIjoiOTY5MGZkYTMtNTViNC00Zjk5LThkYzctZTI1ZTgwMTExMjkzIn0.I843LMaLNDFo-u49CH-gKv1rz0m3ACBeZr9hNVqY8xOzgAUeevuYN8quUX-1i9bIkx-ZlrXVdKZSy3SUDTjHDg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

