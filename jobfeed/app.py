"""Small HTTP API.  Run from the project root:  python -m jobfeed.app"""
from pathlib import Path
from flask import Flask, jsonify, request
from jobfeed.feed import load, search

DATA = Path(__file__).resolve().parent.parent / "data" / "jobs.json"
JOBS = load(str(DATA))

app = Flask(__name__)

@app.get("/jobs")
def jobs():
    city = request.args.get("city") or None
    q = request.args.get("q") or None
    fresher_only = request.args.get("fresher_only", "true").lower() != "false"
    return jsonify(search(JOBS, city=city, role_contains=q, fresher_only=fresher_only))

if __name__ == "__main__":
    app.run(debug=True)
