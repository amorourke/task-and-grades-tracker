from app import db
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String

from datetime import date, datetime, timezone

class Task(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(50), index=True)
    details: Mapped[str] = mapped_column(String(200))
    completed: Mapped[bool] = mapped_column(index=True, default=False)
    # Note the type for this column is "date" and sets the default to today's date
    # The lambda here ensures it's called fresh for each row, otherwise it will always be the time we started the app
    done_date: Mapped[date] = mapped_column(index=True, default=lambda: datetime.now(timezone.utc).date())

    def __repr__(self):
        return f"Task(id={self.id}, title='{self.title}', details='{self.details}', completed={self.completed}, done_date={self.done_date})"
class StudentGrade(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(20), index=True)
    email: Mapped[str] = mapped_column(String(50))
    grade: Mapped[int] = mapped_column(index=True, default=False)

    def __repr__(self):
        return f"StudentGrade(id={self.id}, name='{self.name}', email='{self.email}', grade={self.grade})"
