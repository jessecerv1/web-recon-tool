import os

from flask import Flask, render_template, request
from recon import run_recon
from ai_summary import summarize_findings

app = Flask(__name__)


@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")


@app.route("/scan", methods=["POST"])
def scan():
    url = request.form.get("url", "").strip()
    if not url.startswith("http"):
        url = "http://" + url

    findings = run_recon(url)
    ai_summary = summarize_findings(findings)

    return render_template("results.html", url=url, findings=findings, ai_summary=ai_summary)


if __name__ == "__main__":
    # Debug mode enables Werkzeug's interactive debugger, which lets anyone who can
    # reach this server run arbitrary Python code if an unhandled exception occurs.
    # Controlled by an env var so it defaults to OFF everywhere except your own
    # local dev loop, where you can opt in with: export FLASK_DEBUG=1
    debug_mode = os.environ.get("FLASK_DEBUG", "0") == "1"
    app.run(debug=debug_mode, host="127.0.0.1", port=5000)
