from flask import Flask, render_template, request, redirect, url_for, flash
from pathlib import Path
from datetime import datetime
import json

app = Flask(__name__)
app.secret_key = "replace-this-before-deployment"
ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data" / "certificates.json"
FEEDBACK = ROOT / "data" / "feedback.json"

def get_certificates():
    with DATA.open(encoding="utf-8") as file:
        return json.load(file)

@app.context_processor
def common():
    return {"year": datetime.now().year}

@app.route("/")
def home():
    return render_template("index.html", featured=get_certificates()[:3], total=len(get_certificates()))

@app.route("/certificates")
def certificates():
    all_items = get_certificates()
    q = request.args.get("q", "").strip().lower()
    category = request.args.get("category", "")
    items = [x for x in all_items if (not q or q in x["name"].lower() or q in x["summary"].lower() or q in x["category"].lower()) and (not category or x["category"] == category)]
    categories = sorted({x["category"] for x in all_items})
    return render_template("certificates.html", items=items, categories=categories, q=request.args.get("q", ""), category=category)

@app.route("/certificate/<slug>")
def detail(slug):
    item = next((x for x in get_certificates() if x["id"] == slug), None)
    if item is None:
        return render_template("404.html"), 404
    return render_template("detail.html", item=item)

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/faq")
def faq():
    return render_template("faq.html")

@app.route("/feedback", methods=["GET", "POST"])
def feedback():
    if request.method == "POST":
        message = request.form.get("message", "").strip()
        if not message:
            flash("Please enter your feedback.", "error")
            return redirect(url_for("feedback"))
        entries = []
        if FEEDBACK.exists():
            try:
                entries = json.loads(FEEDBACK.read_text(encoding="utf-8"))
            except json.JSONDecodeError:
                entries = []
        entries.append({"name": request.form.get("name", "Anonymous")[:60], "message": message[:1000], "date": datetime.now().isoformat(timespec="minutes")})
        FEEDBACK.write_text(json.dumps(entries, indent=2), encoding="utf-8")
        flash("Thank you. Your feedback has been saved in this demo.", "success")
        return redirect(url_for("feedback"))
    return render_template("feedback.html")

@app.errorhandler(404)
def not_found(error):
    return render_template("404.html"), 404

if __name__ == "__main__":
    app.run(debug=True)
