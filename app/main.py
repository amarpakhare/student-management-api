from fastapi import FastAPI

from app.database import Base, engine
from app.routes.students import router as student_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Student Management API",
    description="REST API for managing student records",
    version="1.0.0"
)

app.include_router(student_router)


@app.get("/")
def root():
    return {"message": "Student Management API is running"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}