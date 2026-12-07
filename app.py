from flask import Flask, jsonify, request

from jobfeed.feed import load, search

app = Flask(__name__)


@app.get("/jobs")
def get_jobs():
    jobs = load()

    results = search(
        jobs,
        city=request.args.get("city"),
        role_contains=request.args.get("q"),
    )

    return jsonify(results)


if __name__ == "__main__":
    app.run(debug=False)
