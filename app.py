from flask import Flask, render_template, request, redirect, session
from models import db, User, Expense

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///expenses.db"
app.config["SECRET_KEY"] = "supersecret"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

# -----------------------------
# Create tables
# -----------------------------
with app.app_context():
    db.create_all()

# -----------------------------
# Register
# -----------------------------
@app.route("/register", methods=["GET","POST"])
def register():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        user = User(username=username, password=password)
        db.session.add(user)
        db.session.commit()

        return redirect("/login")

    return render_template("register.html")

# -----------------------------
# Login
# -----------------------------
@app.route("/login", methods=["GET","POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        user = User.query.filter_by(username=username, password=password).first()

        if user:
            session["user_id"] = user.id
            return redirect("/")
    
    return render_template("login.html")

# -----------------------------
# Logout
# -----------------------------
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")

# -----------------------------
# Dashboard
# -----------------------------
@app.route("/", methods=["GET","POST"])
def index():
    if "user_id" not in session:
        return redirect("/login")

    user = User.query.get(session["user_id"])

    if request.method == "POST":
        amount = request.form["amount"]
        category = request.form["category"]
        description = request.form["description"]

        expense = Expense(
            title=description,
            amount=amount,
            user_id=user.id
        )

        db.session.add(expense)
        db.session.commit()

        return redirect("/")

    expenses = Expense.query.filter_by(user_id=user.id).all()

    return render_template("index.html", expenses=expenses)

# -----------------------------
if __name__ == "__main__":
    app.run(debug=True)
