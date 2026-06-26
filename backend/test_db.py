from app.database import SessionLocal

db = SessionLocal()

print(db)

db.close()