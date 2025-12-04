from flask import Flask, render_template, request, redirect, url_for
from models import db, Task
import os

app = Flask(__name__)

# CONFIGURACIÓN
app.config['SECRET_KEY'] = 'dev'
db_path = os.path.join(os.getcwd(), "instance", "app.db")
app.config['SQLALCHEMY_DATABASE_URI'] = f"sqlite:///{db_path}"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

# CREAR BASE DE DATOS SI NO EXISTE
with app.app_context():
    if not os.path.exists("instance"):
        os.makedirs("instance")
    db.create_all()


# RUTA PRINCIPAL (LISTAR)
@app.route("/")
def index():
    tasks = Task.query.all()
    return render_template("index.html", tasks=tasks)


# CREAR
@app.route("/add", methods=["POST"])
def add():
    title = request.form.get("title")
    description = request.form.get("description")

    if title:
        new_task = Task(title=title, description=description)
        db.session.add(new_task)
        db.session.commit()

    return redirect(url_for("index"))


# ELIMINAR
@app.route("/delete/<int:id>")
def delete(id):
    task = Task.query.get(id)
    db.session.delete(task)
    db.session.commit()
    return redirect(url_for("index"))


# ACTUALIZAR
@app.route("/update/<int:id>", methods=["POST"])
def update(id):
    task = Task.query.get(id)
    task.title = request.form.get("title")
    task.description = request.form.get("description")
    db.session.commit()
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
