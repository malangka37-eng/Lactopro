from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/products/stage1")
def stage1():
    return render_template("products/stage1.html")

@app.route("/products/stage2")
def stage2():
    return render_template("products/stage2.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
