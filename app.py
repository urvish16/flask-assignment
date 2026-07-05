import json
from flask import Flask, jsonify, render_template, request, redirect, url_for
from pymongo import MongoClient
from pymongo.errors import PyMongoError

app = Flask(__name__)

# MongoDB Atlas connection string - replace with your own URI
MONGO_URI = "mongodb+srv://<username>:<password>@cluster0.mongodb.net/?retryWrites=true&w=majority"
DB_NAME = "flask_assignment"
COLLECTION_NAME = "students"


def get_collection():
    client = MongoClient(MONGO_URI)
    db = client[DB_NAME]
    return db[COLLECTION_NAME]


# Task 1: /api route - reads from data.json and returns JSON response
@app.route("/api")
def api():
    with open("data.json", "r") as f:
        data = json.load(f)
    return jsonify(data)


# Task 2: Form page
@app.route("/", methods=["GET"])
def index():
    return render_template("index.html", error=None)


# Task 2: Handle form submission - insert into MongoDB Atlas
@app.route("/submit", methods=["POST"])
def submit():
    try:
        name = request.form.get("name")
        course = request.form.get("course")
        marks = request.form.get("marks")

        student = {
            "name": name,
            "course": course,
            "marks": int(marks)
        }

        collection = get_collection()
        collection.insert_one(student)

        return redirect(url_for("success"))

    except PyMongoError as e:
        return render_template("index.html", error=str(e))
    except Exception as e:
        return render_template("index.html", error=str(e))


# Task 2: Success page
@app.route("/success")
def success():
    return render_template("success.html")


if __name__ == "__main__":
    app.run(debug=True)
