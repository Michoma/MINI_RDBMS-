import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

from flask import Flask, request, render_template
from rdbms.engine import Database

app = Flask(__name__)
db = Database()

# Initialize users table
from rdbms.table import Table
if "users" not in db.tables:
    db.tables["users"] = Table("users", {"id": "INT", "name": "TEXT"}, "id")

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        id_val = request.form.get("id", "").strip()
        name_val = request.form.get("name", "").strip()
        
        if id_val and name_val:
            db.tables["users"].insert({
                "id": int(id_val),
                "name": name_val
            })
    users = db.tables["users"].select()
    return render_template("index.html", users=users)

app.run(debug=True)
