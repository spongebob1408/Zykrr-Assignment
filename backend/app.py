from flask import Flask, request, jsonify
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# ✅ Enable CORS properly
CORS(app)

# ✅ Database config
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///tickets.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# ✅ DB Model
class Ticket(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    message = db.Column(db.String(500))
    category = db.Column(db.String(50))
    priority = db.Column(db.String(10))
    keywords = db.Column(db.String(200))
    confidence = db.Column(db.Float)

# ✅ Create DB safely
with app.app_context():
    db.create_all()

# ✅ Rules
CATEGORY_KEYWORDS = {
    "Billing": ["refund", "payment", "invoice"],
    "Technical": ["error", "bug", "issue", "crash", "down"],
    "Account": ["login", "password", "account", "signup"],
    "Feature Request": ["feature", "improve", "add"]
}

URGENCY = ["urgent", "asap", "immediately"]

# ✅ Confidence Function
def calculate_confidence(matched_keywords, category_keywords):
    if not matched_keywords:
        return 0.1
    return round(len(matched_keywords) / len(category_keywords), 2)

# ✅ Main Classification Logic
def analyze(text):
    text = text.lower()

    # 🔥 Custom Rule (highest priority)
    if "refund" in text:
        return "Billing", "P1", ["refund"], 0.95

    best_category = "Other"
    best_score = 0
    matched_keywords = []

    # Find best category
    for category, keywords in CATEGORY_KEYWORDS.items():
        matches = [k for k in keywords if k in text]

        if len(matches) > best_score:
            best_score = len(matches)
            best_category = category
            matched_keywords = matches

    # Confidence
    confidence = calculate_confidence(
        matched_keywords,
        CATEGORY_KEYWORDS.get(best_category, [])
    )

    # Priority Logic
    if any(u in text for u in URGENCY):
        priority = "P1"
    elif "down" in text:
        priority = "P0"
    elif best_category == "Billing":
        priority = "P2"
    else:
        priority = "P3"

    return best_category, priority, matched_keywords, confidence


# ✅ Handle preflight (CORS fix)
@app.before_request
def handle_options():
    if request.method == "OPTIONS":
        return '', 200


# ✅ Analyze API
@app.route("/tickets/analyze", methods=["POST"])
def analyze_ticket():
    data = request.get_json()

    # Accept both "message" and "text" (robust)
    message = data.get("message") or data.get("text")

    if not message:
        return jsonify({"error": "Message required"}), 400

    category, priority, keywords, confidence = analyze(message)

    # Save to DB
    ticket = Ticket(
        message=message,
        category=category,
        priority=priority,
        keywords=",".join(keywords),
        confidence=confidence
    )
    db.session.add(ticket)
    db.session.commit()

    return jsonify({
        "category": category,
        "priority": priority,
        "keywords": keywords,
        "confidence": confidence
    })


# ✅ Get all tickets
@app.route("/tickets", methods=["GET"])
def get_tickets():
    tickets = Ticket.query.order_by(Ticket.id.desc()).all()

    return jsonify([
        {
            "message": t.message,
            "category": t.category,
            "priority": t.priority,
            "keywords": t.keywords.split(",") if t.keywords else [],
            "confidence": t.confidence
        } for t in tickets
    ])


# ✅ Run server
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)