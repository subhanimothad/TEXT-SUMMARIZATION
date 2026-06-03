from flask import Flask, render_template, request, jsonify
from transformers import pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
import numpy as np

app = Flask(__name__, static_folder="static", template_folder="templates")

MODEL_NAME = "sshleifer/distilbart-cnn-12-6"

summarizer = pipeline("text-generation", model=MODEL_NAME, tokenizer=MODEL_NAME)


def preprocess_text(text: str) -> str:
    return text.strip()


def extractive_summary(text: str, max_sentences: int = 3) -> str:
    sentences = [sentence.strip() for sentence in text.replace("\n", " ").split(".") if sentence.strip()]
    if len(sentences) <= max_sentences:
        return ". ".join(sentences)

    vectorizer = TfidfVectorizer(stop_words="english")
    tfidf = vectorizer.fit_transform(sentences)
    sentence_scores = np.asarray(tfidf.sum(axis=1)).ravel()
    best_indices = np.argsort(sentence_scores)[::-1][:max_sentences]
    selected = [sentences[index] for index in sorted(best_indices)]
    return ". ".join(selected)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/summarize", methods=["POST"])
def summarize():
    data = request.get_json(force=True)
    text = data.get("text", "")
    if not text.strip():
        return jsonify({"error": "Please enter text to summarize."}), 400

    text = preprocess_text(text)
    prompt_value = data.get("prompt", "").strip()
    if len(text) < 20:
        return jsonify({"error": "Please enter a longer text for a meaningful summary."}), 400

    prompt_text = prompt_value or "Summarize the following text in a concise way."
    model_input = f"{prompt_text}\n\n{text}"
    result = summarizer(model_input, max_new_tokens=120, do_sample=False)
    summary_text = result[0].get("generated_text") or result[0].get("summary_text")
    summary_text = summary_text.strip() if summary_text else ""
    extractive_text = extractive_summary(text, max_sentences=3)

    return jsonify({
        "prompt": prompt_text,
        "summary": summary_text,
        "extractive": extractive_text,
    })


if __name__ == "__main__":
    app.run(debug=True, port=5000)
