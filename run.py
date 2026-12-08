from flask import Flask, render_template, request, redirect, url_for, jsonify

from app.monitor import monitor_api
from app.database import init_db, save_metric, get_metrics

app = Flask(__name__)

# Initialize database
init_db()


@app.route("/", methods=["GET", "POST"])
def dashboard():

    if request.method == "POST":
        url = request.form.get("url", "").strip()

        if url:
            if not url.startswith(("http://", "https://")):
                url = "https://" + url

            result = monitor_api(url)
            save_metric(result)

        return redirect(url_for("dashboard"))

    metrics = get_metrics()

    return render_template(
        "index.html",
        metrics=metrics
    )

@app.route("/api/metrics")
def metrics_api():
    metrics = get_metrics()
    return jsonify(metrics)

if __name__ == "__main__":
    app.run(debug=True)