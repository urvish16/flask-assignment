from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = Document()

title = doc.add_heading('Flask & MongoDB Assignment', 0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p.add_run('GitHub Repository: https://github.com/urvish16/flask-assignment')
run.bold = True
doc.add_paragraph()

def add_code(doc, code):
    p = doc.add_paragraph()
    run = p.add_run(code)
    run.font.name = 'Courier New'
    run.font.size = Pt(9)
    run.font.color.rgb = RGBColor(0x00, 0x00, 0x80)

def add_output(doc, text):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.font.name = 'Courier New'
    run.font.size = Pt(9)
    run.font.color.rgb = RGBColor(0x00, 0x60, 0x00)

# ── Task 1 ──────────────────────────────────────────────
doc.add_heading('Task 1: Flask /api Route', level=1)
doc.add_paragraph(
    'A Flask route /api that reads student data from a backend JSON file '
    'and returns it as a JSON response.'
)

doc.add_heading('Project Structure:', level=2)
add_code(doc,
"""flask-assignment/
├── app.py
├── data.json
├── requirements.txt
└── templates/
    ├── index.html
    └── success.html""")

doc.add_heading('data.json (Backend File):', level=2)
add_code(doc,
"""[
  { "id": 1, "name": "Alice",   "course": "Python",     "marks": 92 },
  { "id": 2, "name": "Bob",     "course": "Flask",      "marks": 85 },
  { "id": 3, "name": "Charlie", "course": "MongoDB",    "marks": 78 },
  { "id": 4, "name": "Diana",   "course": "JavaScript", "marks": 90 }
]""")

doc.add_heading('app.py — /api route:', level=2)
add_code(doc,
"""import json
from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/api")
def api():
    with open("data.json", "r") as f:
        data = json.load(f)
    return jsonify(data)

if __name__ == "__main__":
    app.run(debug=True)""")

doc.add_heading('Explanation:', level=2)
doc.add_paragraph(
    'open("data.json", "r") opens the JSON file in read mode. '
    'json.load(f) parses it into a Python list. '
    'jsonify() converts the list into a proper JSON HTTP response with Content-Type: application/json.'
)

doc.add_heading('API Output (http://127.0.0.1:5000/api):', level=2)
add_output(doc,
"""[
  { "course": "Python",     "id": 1, "marks": 92, "name": "Alice"   },
  { "course": "Flask",      "id": 2, "marks": 85, "name": "Bob"     },
  { "course": "MongoDB",    "id": 3, "marks": 78, "name": "Charlie" },
  { "course": "JavaScript", "id": 4, "marks": 90, "name": "Diana"   }
]""")

doc.add_paragraph()

# ── Task 2 ──────────────────────────────────────────────
doc.add_heading('Task 2: Form with MongoDB Atlas Submission', level=1)
doc.add_paragraph(
    'A web form that collects student data and inserts it into MongoDB Atlas. '
    'On success the user is redirected to a success page. '
    'On error the error message is shown on the same form page.'
)

doc.add_heading('app.py — Form routes:', level=2)
add_code(doc,
"""from flask import render_template, request, redirect, url_for
from pymongo import MongoClient
from pymongo.errors import PyMongoError

MONGO_URI = "mongodb+srv://<username>:<password>@cluster0.mongodb.net/"

def get_collection():
    client = MongoClient(MONGO_URI)
    return client["flask_assignment"]["students"]

@app.route("/", methods=["GET"])
def index():
    return render_template("index.html", error=None)

@app.route("/submit", methods=["POST"])
def submit():
    try:
        student = {
            "name":   request.form.get("name"),
            "course": request.form.get("course"),
            "marks":  int(request.form.get("marks"))
        }
        get_collection().insert_one(student)
        return redirect(url_for("success"))
    except PyMongoError as e:
        return render_template("index.html", error=str(e))
    except Exception as e:
        return render_template("index.html", error=str(e))

@app.route("/success")
def success():
    return render_template("success.html")""")

doc.add_heading('Explanation:', level=2)
doc.add_paragraph(
    'GET / renders the empty form. '
    'POST /submit reads form fields via request.form, builds a dict, and calls insert_one() to save to MongoDB Atlas. '
    'On success, redirect(url_for("success")) sends the user to /success which displays "Data Submitted Successfully". '
    'On any exception (connection error, validation error), the except block re-renders index.html passing the error '
    'message so it appears on the same page without redirecting.'
)

doc.add_heading('templates/index.html (Form Page):', level=2)
add_code(doc,
"""<form action="/submit" method="POST">
    <input type="text"   name="name"   placeholder="Student Name" required>
    <input type="text"   name="course" placeholder="Course"       required>
    <input type="number" name="marks"  placeholder="Marks"        required>
    <button type="submit">Submit</button>
</form>

{% if error %}
    <div class="error">Error: {{ error }}</div>
{% endif %}""")

doc.add_heading('templates/success.html (Success Page):', level=2)
add_code(doc,
"""<h2>Data Submitted Successfully</h2>
<p>Your student data has been saved to MongoDB Atlas.</p>
<a href="/">Submit Another</a>""")

doc.add_heading('How to Run:', level=2)
add_code(doc,
"""# 1. Install dependencies
pip install flask pymongo

# 2. Set your MongoDB Atlas URI in app.py

# 3. Run the app
python3 app.py

# 4. Open browser
#    Form  →  http://127.0.0.1:5000/
#    API   →  http://127.0.0.1:5000/api""")

output_path = '/home/urvish-soni/Desktop/flask-assignment/Flask_Assignment.docx'
doc.save(output_path)
print(f'Saved: {output_path}')
