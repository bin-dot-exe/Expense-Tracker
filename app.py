from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>Expense tracker</h1><p>IT WORKS</p>"

if __name__ == "__main__":
    app.run(debug=True)
