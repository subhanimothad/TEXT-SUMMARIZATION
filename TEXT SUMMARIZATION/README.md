# Text Summarization App

A simple text summarization web app using:
- `transformers` for abstractive summarization
- `scikit-learn` and `numpy` for extractive sentence scoring
- `Flask` for a lightweight frontend backend

## Setup

1. Create and activate a Python environment.
2. Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

3. Run the app:

```powershell
python app.py
```

4. Open your browser at `http://127.0.0.1:5000`

## Usage

Paste text into the input box and click **Summarize**. You can also add an optional prompt or instruction to guide the summarization style.

The app returns:
> Note: This app also requires `torch` for the Transformers backend, which is included in `requirements.txt`.
