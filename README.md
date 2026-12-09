# Ocean Shipping NLP Chatbot 🚢

An educational, locally hosted customer-support chatbot for common **container shipping** inquiries. Built by combining an NLP lab (NLTK, spaCy, and Hugging Face Transformers) with a web interface (HTML, CSS, JavaScript) and a Flask API.

> **Disclaimer:** This is an independent educational project with fictional examples, not an official shipping line application. It is not connected to live vessel schedules, container tracking systems, customer records, or company infrastructure. Do not enter sensitive shipment or customer information.

## Features

- Chat interface for vessel delays, container tracking, bookings, bills of lading, demurrage, detention, and cargo release.
- Rule-based inquiry matching against a shipping support knowledge base.
- An expandable **View NLP analysis** panel for each response, showing:
  - **Tokenization** and **part-of-speech tagging** via NLTK
  - **Named entity recognition** (NER) via spaCy
  - **Sentiment classification** via a pretrained Hugging Face Transformers model
- Flask `POST /chat` endpoint that sends structured JSON to the browser.
- Basic API input validation and safe display of user text.

**How the model works:** Sentiment and NER are derived from pretrained models. The chatbot's actual answer is selected using keyword rules; the NLP analysis is shown for learning and is **not** used to generate a response. This project does not train a custom machine learning model or generate responses using an LLM.

## Tech stack

| Layer | Tools |
| --- | --- |
| Frontend | HTML, CSS, JavaScript |
| API | Python, Flask |
| NLP | NLTK, spaCy, Hugging Face Transformers, PyTorch |
| Knowledge base | Python dictionary with shipping inquiry responses |

## Project structure

```text
ocean-shipping-nlp-chatbot/
├── app.py                 # Flask web app and /chat endpoint
├── nlp_engine.py          # NLP analysis and rule-based shipping responses
├── requirements.txt       # Python dependencies
├── templates/
│   └── index.html         # Chat interface
└── static/
    ├── styles.css         # Chat interface styling
    └── chatbot.js         # Browser-to-Flask communication
```

## Run locally

Python **3.10 or 3.11** is recommended.

1. Clone or download the repository and open a terminal in its root directory.
2. Create and activate a virtual environment:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate  # macOS / Linux
   # On Windows: .venv\Scripts\activate
   ```

3. Install requirements and models:

   ```bash
   python -m pip install -r requirements.txt
   python -m spacy download en_core_web_sm
   python -m nltk.downloader punkt punkt_tab averaged_perceptron_tagger averaged_perceptron_tagger_eng
   ```

4. Start the server:

   ```bash
   python app.py
   ```

5. Open **http://127.0.0.1:5000** in your browser.

The first installation/startup may download model weights. An internet connection is required for setup. Models are loaded in Python when the app starts, so initial startup can take longer than a simple Flask app.

## Example questions

- "Why is my shipment delayed due to port congestion?"
- "How can I track my container?"
- "I need help with a booking."
- "How do I amend my bill of lading?"
- "Why was I charged demurrage?"
- "When do detention charges apply?"
- "What do I need for cargo release?"

The prototype returns general guidance, not live shipment status. Its rule-based matcher responds to the **first matching keyword**; it may not understand synonyms, context, or complex multiple-intent questions.

## API example

```bash
curl -X POST http://127.0.0.1:5000/chat \
  -H 'Content-Type: application/json' \
  -d '{"message":"Why is my vessel delayed?"}'
```

The JSON response contains `response`, `intent`, `tokens`, `pos`, `entities`, and `sentiment`. Messages must be 1–2000 characters long.

## Future ideas

- Train a labeled shipping-inquiry intent classifier instead of matching keywords.
- Introduce shipping-specific entity extraction for booking, voyage, vessel, and container identifiers.
- Add automated tests, accessibility improvements, and deployment configuration.
- Integrate an authorized shipping API using proper authentication and privacy controls.

**Deployment note:** Hosting the code on GitHub does not run the Flask application. To share an interactive public chatbot, a separate Python-capable hosting service and appropriate deployment configuration are required.
