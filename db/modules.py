from sqlalchemy import ForeignKey, create_engine
from sqlalchemy import String
from sqlalchemy.orm import DeclarativeBase, relationship, Session
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
import time
from sqlalchemy.exc import OperationalError

engine = create_engine('postgresql+psycopg2://postgres:1234@db:5432/postgres')

def create_tables():
    for i in range(10):
        try:
            Base.metadata.create_all(engine)
            print("Jadvallar yaratildi!")
            break
        except OperationalError:
            print(f"DB tayyor emas, {i+1}/10 urinish...")
            time.sleep(3)

class Base(DeclarativeBase):
    pass


class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(255))

class Student(Base):
    __tablename__ = 'students'
    id: Mapped[int] = mapped_column(primary_key=True)
    fullname: Mapped[str]
    subjects: Mapped[list["Subject"]] = relationship(secondary="students_subjects", back_populates="students")

class StudentSubject(Base):
    __tablename__ = 'students_subjects'
    id: Mapped[int] = mapped_column(primary_key=True)
    student_id: Mapped[int] = mapped_column(ForeignKey("students.id", ondelete="cascade"))
    subject_id: Mapped[int] = mapped_column(ForeignKey("subjects.id", ondelete="cascade"))

class Subject(Base):
    __tablename__ = 'subjects'
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str]
    students: Mapped[list["Student"]] = relationship(secondary="students_subjects", back_populates="subjects")

    def __repr__(self):
        return f"{self.title}"

if __name__ == "__main__":
    Base.metadata.create_all(engine)

metadata = Base.metadata
session = Session(engine)

create_tables()

# qry = insert(User).values(name = 'Sanjarbek')
# qry = update(User).values(name='Alex').where(User.id == 2)
# qry = delete(User).where(User.id == 1)
# session.execute(qry)
# session.commit()



