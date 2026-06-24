from flask import Flask, request, jsonify
from transformers import pipeline

app = Flask(__name__)
app.config['JSONIFY_PRETTYPRINT_REGULAR'] = True

# Load pretrained model for text generation

pipeline = pipeline(
    "question-answering", model="distilbert-base-uncased-distilled-squad"
)


@app.route("/answer", methods=["POST"])
def answer():
    data = request.get_json()
    question = data.get("question")
    context = data.get("context")

    if not question or not context:
        return jsonify({"error": "Both question and context are required."}), 400

    try:
        result = pipeline(question=question, context=context)
        return jsonify({"answer": result["answer"], "score": result["score"]})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
