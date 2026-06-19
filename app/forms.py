from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, DateField, BooleanField, TextAreaField
from wtforms.fields.numeric import IntegerField
from wtforms.validators import DataRequired, Length, NumberRange
from datetime import datetime, timezone


class TaskForm(FlaskForm):
    title = StringField("Task title", validators=[DataRequired(), Length(max=50)])
    details = TextAreaField("Details", validators=[DataRequired(), Length(max=200)])
    completed = BooleanField("Completed?")
    done_date = DateField(
        "Due date / Completion date",
        format="%Y-%m-%d",
        default=lambda: datetime.now(timezone.utc).date(),
        validators=[DataRequired()],
    )
    submit = SubmitField("Submit")

class CompleteTaskForm(FlaskForm):
    submit = SubmitField("Mark As Complete")

class GradeForm(FlaskForm):
    name = StringField("Name", validators=[DataRequired(), Length(max=50)])
    email = StringField("Email", validators=[DataRequired()])
    grade = IntegerField("Grade", validators=[DataRequired(), NumberRange(max=100)])
    submit = SubmitField("Submit")

class SearchForm(FlaskForm):
    email = StringField("Search with email")
    submit = SubmitField("Search")