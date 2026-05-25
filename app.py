from flask import Flask, render_template, request, jsonify
from agent import run_agent

app = Flask(__name__)

# ── Main page ─────────────────────────────────────────────────


@app.route("/")
def index():
    return render_template("index.html")

# ── Research endpoint ─────────────────────────────────────────


@app.route("/research", methods=["POST"])
def research():
    data = request.get_json()
    query = data.get("query", "").strip()

    if not query:
        return jsonify({"error": "Please enter a research topic"}), 400

    try:
        result = run_agent(query)
        return jsonify({
            "answer": result["answer"],
            "steps": result["steps"]
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True)
