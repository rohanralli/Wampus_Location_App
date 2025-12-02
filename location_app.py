
from flask import Flask, request, jsonify, render_template

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.post("/report-location")
def report_location():
    data = request.get_json(force=True)
    if "latitude" not in data or "longitude" not in data:
        return jsonify({"error": "latitude and longitude required"}), 400
    return jsonify({"status": "ok", "received": data})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
