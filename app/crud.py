from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import Student
from app.schemas import StudentCreate, StudentUpdate


def create_student(db: Session, student: StudentCreate):
    db_student = Student(**student.model_dump())

    db.add(db_student)
    db.commit()
    db.refresh(db_student)

    return db_student


def get_students(db: Session):
    statement = select(Student).order_by(Student.id)
    return db.scalars(statement).all()


def get_student(db: Session, student_id: int):
    return db.get(Student, student_id)


def update_student(
    db: Session,
    db_student: Student,
    student_data: StudentUpdate
):
    updates = student_data.model_dump(exclude_unset=True)

    for field, value in updates.items():
        setattr(db_student, field, value)

    db.commit()
    db.refresh(db_student)

    return db_student


def delete_student(db: Session, db_student: Student):
    db.delete(db_student)
    db.commit()