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

# class StatisticsCustomer(Base):
#     __tablename__ = "statistics_customers"
#     id: Mapped[int] = mapped_column(primary_key=True)
#     last_payment_at: Mapped[str] = mapped_column(TIMESTAMP, server_default=func.now())
#     debt: Mapped[int] = mapped_column(DECIMAL)
#     customer_id: Mapped[int] = mapped_column(ForeignKey("customers.id", ondelete="cascade"))
#
#     def __repr__(self) -> str:
#         return f"StatisticsCustomer(id={self.id}, last_payment={self.last_payment_at}, debt={self.debt}, customer_id={self.customer_id})"
#
# class Customer(Base):
#     __tablename__ = "customers"
#     id: Mapped[int] = mapped_column(primary_key=True)
#     fullname: Mapped[str] = mapped_column(String(30))
#     address: Mapped[str] = mapped_column(String(30))
#     phone_number: Mapped[str] = mapped_column(String(30))
#     created_at: Mapped[str] = mapped_column(TIMESTAMP, server_default=func.now())
#
# class Payment(Base):
#     __tablename__ = "payments"
#     id: Mapped[int] = mapped_column(primary_key=True)
#     order_id: Mapped[int] = mapped_column(ForeignKey("orders.id", ondelete="cascade"))
#     amount: Mapped[float] = mapped_column(DECIMAL)
#
# class Order(Base):
#     __tablename__ = "orders"
#     id: Mapped[int] = mapped_column(primary_key=True)
#     customer_id: Mapped[int] = mapped_column(ForeignKey("customers.id", ondelete="cascade"))
#     dealer_id: Mapped[int] = mapped_column(ForeignKey("staffs.id", ondelete="cascade"))
#     total_price: Mapped[float] = mapped_column(DECIMAL(8,2))
#     total_amount: Mapped[int]
#     product_id: Mapped[int] = mapped_column(ForeignKey("products.id", ondelete="cascade"))
#     created_at: Mapped[str] = mapped_column(TIMESTAMP, server_default=func.now())
#     status: Mapped[str] = mapped_column(String(30))
#
# class Product(Base):
#     __tablename__ = "products"
#     id: Mapped[int] = mapped_column(primary_key=True)
#     quantity: Mapped[int]
#     created_at: Mapped[str] = mapped_column(TIMESTAMP, server_default=func.now())
#     egg_type_id: Mapped[int] = mapped_column(ForeignKey("egg_types.id", ondelete="cascade"))
#
# class EggType(Base):
#     __tablename__ = "egg_types"
#     id: Mapped[int] = mapped_column(primary_key=True)
#     name: Mapped[str] = mapped_column(String(30))
#     price: Mapped[float] = mapped_column(DECIMAL(8,2))
#
# class Staff(Base):
#     __tablename__ = "staffs"
#     id: Mapped[int] = mapped_column(primary_key=True)
#     fullname: Mapped[str] = mapped_column(String(30))
#     salary: Mapped[float] = mapped_column(DECIMAL(8,2))
#     role: Mapped[str] = mapped_column(String(30))
#     created_at: Mapped[str] = mapped_column(TIMESTAMP, server_default=func.now())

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



