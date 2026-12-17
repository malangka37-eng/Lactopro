from flask import Flask, render_template, send_from_directory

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

@app.route("/service-worker.js")
def service_worker():
    return send_from_directory("static", "sw.js", mimetype="application/javascript")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
