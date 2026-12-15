from sqlalchemy.orm import Session
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import declarative_base


Base = declarative_base()

# Счётчик даёт уникальные имена без uuid и без зависимости от времени/рандома.
_counter = 0


def _next_name(prefix):
    global _counter
    _counter += 1
    return f"{prefix}__lesson9_{_counter}"


class Student(Base):
    __tablename__ = "students"
    id = Column(Integer, primary_key=True)
    full_name = Column(String, nullable=False, unique=True)  # ← свои колонки
    # group_id / created_at / ... — добавьте то, что есть в вашей схеме


def test_create_student(session):
    """Добавление: строка появляется и её можно прочитать тем же запросом."""
    name = _next_name("add")
    student = Student(full_name=name)
    session.add(student)
    session.flush()

    fetched = session.get(Student, student.id)
    assert fetched is not None
    assert fetched.full_name == name


def test_update_student(session):
    """Изменение: строка создана внутри теста, обновлена через БД, проверена."""
    name = _next_name("upd")
    student = Student(full_name=name)
    session.add(student)
    session.flush()

    new_name = _next_name("upd_new")
    student.full_name = new_name
    session.flush()

    session.expire(student)
    assert session.get(Student, student.id).full_name == new_name


def test_delete_student(session):
    """Удаление: явный DELETE через БД + проверка отсутствия строки."""
    name = _next_name("del")
    student = Student(full_name=name)
    session.add(student)
    session.flush()

    session.delete(student)
    session.flush()

    assert session.get(Student, student.id) is None
