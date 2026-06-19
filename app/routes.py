from flask_sqlalchemy import SQLAlchemy

from app import app, db
from flask import render_template, redirect, flash, url_for, request
from app.forms import TaskForm, CompleteTaskForm, GradeForm, SearchForm
from app.models import Task, StudentGrade
from sqlalchemy import select, delete
from datetime import datetime, timezone


@app.route('/')
def index():
    return render_template("index.html")


# Part A

@app.route('/add_task', methods=['GET', 'POST'])
def add_task():
    form = TaskForm()
    if form.validate_on_submit():
        print("Validated")
        task = Task(title=form.title.data, details=form.details.data, completed=form.completed.data, done_date=form.done_date.data)
        db.session.add(task)
        db.session.commit()
        flash("Task added!", category="success")
        return redirect(url_for("list_tasks"))
    return render_template("add_task.html", form=form)


@app.route('/list_tasks')
def list_tasks():
    query_completed = select(Task).where(Task.completed == True)
    query_uncompleted = select(Task).where(Task.completed == False)
    completed = db.session.scalars(query_completed)
    uncompleted = db.session.scalars(query_uncompleted)
    form = CompleteTaskForm()
    return render_template("list_tasks.html", completed=completed, uncompleted=uncompleted, form=form)


@app.route('/update_task/<int:task_id>', methods=['GET','POST'])
def update_task(task_id):
    query = select(Task).where(Task.id == task_id)
    task = db.session.scalars(query).one_or_none()
    form = TaskForm(title=task.title, details=task.details, completed=task.completed, done_date=task.done_date)
    if form.validate_on_submit():
        task.title = form.title.data
        task.details = form.details.data
        task.completed = form.completed.data
        task.done_date = form.done_date.data
        db.session.commit()
        flash("Task successfully edited!", category="success")
        return redirect(url_for("list_tasks"))
    return render_template("update_task.html", form=form )


@app.route('/complete_task/<int:task_id>', methods=['POST'])
def complete_task(task_id):
    form = CompleteTaskForm()
    date = datetime.now(timezone.utc).date()
    query = select(Task).where(Task.id == task_id)
    task = db.session.scalars(query).one_or_none()
    if form.validate_on_submit():
        task.completed = True
        task.done_date = date
        db.session.commit()
        flash(f"Task {task.title} marked as complete!", category="success")
        return redirect(url_for("list_tasks"))

    flash(f"Task {task.title} could not be marked as complete", category="warning")
    return redirect(url_for("list_tasks"))

# Part B

@app.route('/add_grade', methods=['GET', 'POST'])
def add_grade():
    form = GradeForm()
    if form.validate_on_submit():
        grade = StudentGrade(
            name=form.name.data,
            email=form.email.data,
            grade=form.grade.data
        )
        db.session.add(grade)
        db.session.commit()
        flash("Successfully added grade", category="success")
        return redirect(url_for("list_grades"))

    return render_template("add_grade.html", form=form)


@app.route('/list_grades')
def list_grades():
    query = select(StudentGrade).order_by(StudentGrade.grade.desc())
    grades = db.session.scalars(query)
    return render_template("list_grades.html", grades=grades)


@app.route('/search_grades', methods=['GET', 'POST'])
def search_grades():
    form = SearchForm()
    email = request.args.get("email")
    query = select(StudentGrade).where(StudentGrade.email == email)
    result = db.session.scalars(query).all()

    return render_template("search_grades.html", form=form, grades=result)