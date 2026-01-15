import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

from flask import Flask, request, render_template
from rdbms.engine import Database

app = Flask(__name__)
db = Database()

# Initialize users table with persistence
from rdbms.table import Table
data_file = Path(__file__).parent.parent / "data" / "users.json"
if "users" not in db.tables:
    db.tables["users"] = Table("users", {"id": "INT", "name": "TEXT"}, "id", str(data_file))

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        name_val = request.form.get("name", "").strip()
        
        if name_val:
            # Auto-generate ID as max existing ID + 1
            existing_ids = [r.get("id", 0) for r in db.tables["users"].rows]
            new_id = max(existing_ids) + 1 if existing_ids else 1
            
            db.tables["users"].insert({
                "id": new_id,
                "name": name_val
            })
    users = db.tables["users"].select()
    return render_template("index.html", users=users)

app.run(debug=True)
