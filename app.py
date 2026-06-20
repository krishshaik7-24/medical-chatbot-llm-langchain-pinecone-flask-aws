from flask import Flask, jsonify, render_template, request

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_message = data.get("message", "").strip()

    if not user_message:
        return jsonify(
            {
                "answer": "Please enter a health-related question."
            }
        ), 400

    answer = (
        "Thank you for your question. This is a temporary response while "
        "we connect the medical knowledge database and AI model. "
        "For urgent symptoms or emergencies, contact a medical professional or call 911."
    )

    return jsonify({"answer": answer})


if __name__ == "__main__":
    app.run(debug=True)