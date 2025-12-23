

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-caff04477520416baf915800f09635e0-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NjY0ODA4MDMsInAiOnsicm9hIjp7Im5zIjpbIjhjOTU0NjAwLWJmMTEtNGVmNS04NzBkLTI5MGYyNWY1NTc5YSJdfSwicnciOnsibnMiOlsiOGM5NTQ2MDAtYmYxMS00ZWY1LTg3MGQtMjkwZjI1ZjU1NzlhIl19fSwicmlkIjoiYjRjZDMwMTYtZTNhZC00MTZkLWJhODYtOTE0MTUxZjZhZDIxIn0.bkKDBT2QNT5DI71TtA0mta6YoqHo1ALeS-VU3D0jXe2A3zJmR7zNtSI129LyN7Zg1m2cpwYwVek_wknrNOLPAQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

