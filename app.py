import sqlite3
from flask import Flask, render_template, request, redirect,url_for

app = Flask(__name__)
DB = "expenses.db"

def get_db():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            description TEXT NOT NULL,
            amount REAL NOT NULL,
            category TEXT NOT NULL DEFAULT 'Other'     
            )
     """)
    conn.commit()
    conn.close()
        

@app.route("/")
def home():
    conn = get_db()
    expenses = conn.execute("SELECT * FROM expenses ORDER BY id DESC").fetchall()
    total = conn.execute("SELECT COALESCE(SUM(amount), 0) FROM expenses").fetchone()[0]
    conn.close()
    error = request.args.get("error")
    return render_template("index.html", expenses=expenses, total=total, error=error)

#route whenever we post data using the add url
@app.route("/add", methods=["POST"])
def add():
    description = request.form.get("description","").strip()
    category =request.form.get("category","").strip() or "Other"
    try: 
        amount = float(request.form.get("amount",""))
    except ValueError:
        return redirect(url_for("home", error="Enter a valid amount."))


    if not description:
        return redirect(url_for("home", error="Description cannot be empty."))
    if amount <=0:
        return redirect(url_for("home", error="Amount has to be a postive number"))

    conn = get_db()
    conn.execute(
        "INSERT INTO expenses (description,amount,category) VALUES (?,?,?)",(description,amount,category),)

    conn.commit()
    conn.close()

    return redirect(url_for("home"))

#route for deletion
@app.route("/delete/<int:expense_id>", methods=["POST"])
def delete(expense_id):
    conn = get_db()
    conn.execute("DELETE FROM expenses WHERE id = ?", (expense_id,))
    conn.commit()
    conn.close()
    return redirect(url_for("home"))



if __name__ == "__main__":
    init_db()
    app.run(debug=True)