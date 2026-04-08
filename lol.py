from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import sessionmaker,Session

class Base(DeclarativeBase):
    pass

class Employee(Base):
    __tablename__ = 'employee'
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    salary: Mapped[float]

engine = create_engine('sqlite:///employee.db')
Base.metadata.create_all(engine)

with Session(engine) as session:
    employee = session.query(Employee).all()
    for emp in employee:
     print(f"{emp.name}: ${emp.salary}")
