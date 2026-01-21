from flask import Flask, jsonify, render_template, request

app = Flask(__name__)


@app.route("/build", methods=["POST"])
def build():
    delay = request.form.get("delay-exec")
    if delay == "true":
        delay_seconds = request.form.get("delay-seconds")
        delay_seconds = int(delay_seconds or 0)
    else:
        delay_seconds = 0
    feature2 = request.form.get("feature2")
    print(delay)
    print(delay_seconds)
    print(feature2)

    if delay_seconds <= 0:
        delay = False
    else:
        delay = True

    features = {
        "delay": {"delay": delay, "delaysecs": delay_seconds},
        "feature2": feature2,
    }
    return jsonify(features), 200


@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)
