from flask import Flask, render_template, request
import sqlite3

db_local = "DD.db"

app = Flask(__name__, static_url_path="/static")


@app.route("/")
def index():
    connect = sqlite3.connect(db_local)
    connect.row_factory = sqlite3.Row
    cursor = connect.cursor()
    cursor.execute("SELECT * FROM Listuser")
    users = cursor.fetchall()
    connect.close()

    return render_template("index.html", user=users)


@app.route("/word")
def word():
    return render_template("word.html")


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/contact")
def contact():
    return render_template("contact.html")


@app.route("/content")
def content():
    return render_template("content.html")


@app.route("/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        name = request.form.get("Name")
        phone = request.form.get("Phone")
        email = request.form.get("Email")
        age = request.form.get("Age")


        connect = sqlite3.connect(db_local)
        cursor = connect.cursor()
        cursor.execute(
            """
                    CREATE TABLE IF NOT EXISTS Listuser (
                    Name TEXT,
                    Phone INTEGER, 
                    Email TEXT,
                    Age INTEGER)"""
        )
        cursor.execute("INSERT INTO Listuser (Name, Phone, Email, Age) VALUES (?, ?, ?, ?)", (name, phone, email, age))
        connect.commit()
        connect.close()

    return render_template("add.html")


if __name__ == "__main__":
    app.run(debug=True, use_reloader=True)
